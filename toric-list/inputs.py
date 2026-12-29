"""Read Paffenholz's smooth reflexive lists locally. No extraction of archive paths."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import tarfile

DIGEST = {
    3: "e7bb68d75afc41bc750a499c65c9d038147b9a612a701992a6271f13f3c2870d",
    4: "19b9eb0634c400866237a30c4f2562f4f6dae6a79c9a6026ed3bf501c8061b5a",
    5: "4ed6b74bed0113098c164dcf3870cfdfa7bf05be3a11edc80653169fa8d8ea61",
    6: "915eac863daeec284d1c8fdcc5f9d06a7498fe929fc4d244625c20768b362d13",
}
SIZES = {3: 18, 4: 124, 5: 866, 6: 7622}


def read(folder, d):
    path = folder/("fano-v%dd.tgz" % d)
    assert sha256(path.read_bytes()).hexdigest() == DIGEST[d]
    fans = {}
    with tarfile.open(path, "r|gz") as f:
        for item in f:
            if not item.isfile():
                continue
            match = re.fullmatch(r'F\.(\d+)D\.(\d+)\.poly', item.name)
            assert match and int(match[1]) == d, item.name
            k = int(match[2])
            assert k not in fans
            data = f.extractfile(item).read().decode("utf8")

            def rows(key):
                section = data.split('name="'+key+'"',1)[1].split("</property>",1)[0]
                r = []
                for v in re.findall(r"<v>([^<]+)</v>",section):
                    if "/" in v:
                        line = list(map(Fraction, v.split()))
                        line = [x/line[0] for x in line]
                        assert all(a.denominator==1 for a in line)
                        r.append(list(map(int, line)))
                    else:
                        r.append(list(map(int, v.split())))

                assert r and all(len(x)==d+1 and x[0]==1 for x in r), (item.name,key)
                return [x[1:] for x in r]

            fans[k] = rows("FACETS"), rows("VERTICES")
    assert len(fans) == SIZES[d]
    return fans


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    folder = Path(sys.argv[1])
    for d in sorted(map(int,sys.argv[2:])) or SIZES:
        fans = read(folder,d)
        print(d, len(fans), min(fans), max(fans), flush=True)
        with (folder/("fans%d.jsonl" % d)).open("w") as out:
            for k,(B,P) in sorted(fans.items()):
                print(json.dumps([d,k,B,P],separators=(",",":")),file=out)
