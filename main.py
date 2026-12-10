import os
import sys


def main():
    if os.path.isdir("/input"):
        names = os.listdir("/input")
        in_path = None
        for name in names:
            if name.endswith(".in"):
                in_path = "/input/" + name
                break
        out_path = "/output/" + in_path[7:-3] + ".out"
        os.makedirs("/output", exist_ok=True)
    elif len(sys.argv) > 1:
        in_path = sys.argv[1]
        out_path = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        return

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        ans = b"0\n"
    else:
        m = nums[1]
        if m:
            edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
            edges.sort()
        else:
            edges = []
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        if taken == need:
            ans = str(total).encode() + b"\n"
        else:
            ans = b"-1\n"
    if out_path is None:
        sys.stdout.buffer.write(ans)
    else:
        with open(out_path, "wb") as f:
            f.write(ans)


if __name__ == "__main__":
    main()
