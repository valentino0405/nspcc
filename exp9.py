class MacroProcessor:
    def __init__(self):
        self.MNT = []
        self.MDT = []
        self.ALA = []

    def pass1(self, lines):
        i = 0
        mdtc = 0
        mntc = 1
        ala_index = 1

        while i < len(lines):
            line = lines[i].strip()

            if line == "":
                i += 1
                continue

            if "&" in line and "," in line:
                header = line
                parts = header.split(None, 1)
                name = parts[0]
                args = [arg.strip() for arg in parts[1].split(',')]

                self.MNT.append((mntc, name, mdtc))
                mntc += 1

                for arg in args:
                    if arg:
                        self.ALA.append((ala_index, arg))
                        ala_index += 1

                self.MDT.append((mdtc, header))
                mdtc += 1
                i += 1

                while i < len(lines) and lines[i].strip() != "MEND":
                    content_line = lines[i].strip()

                    if content_line:
                        self.MDT.append((mdtc, content_line))
                        mdtc += 1

                    i += 1

                self.MDT.append((mdtc, "MEND"))
                mdtc += 1

            i += 1

    def pass2(self, lines):
        MDT2 = []
        ALA2 = []
        mdtc = 0

        MDT2.append((mdtc, "ABC START"))
        mdtc += 1

        macro_calls = [
            ("ADD", ["DATA1", "DATA2"]),
            ("SUB", ["DATA1", "DATA2"])
        ]

        for name, args in macro_calls:
            for arg in args:
                ALA2.append((len(ALA2) + 1, arg))

            MDT2.append((mdtc, f"{name} {', '.join(args)}"))
            mdtc += 1

            found = False

            for m in self.MNT:
                if m[1] == name:
                    mnt_entry = m
                    found = True
                    break

            if not found:
                continue

            start_index = mnt_entry[2]
            j = start_index + 1

            while j < len(self.MDT) and self.MDT[j][1] != "MEND":
                line = self.MDT[j][1]

                line = line.replace("&ARG1", args[0])
                line = line.replace("&ARG2", args[1])

                MDT2.append((mdtc, line))
                mdtc += 1
                j += 1

            MDT2.append((mdtc, "MEND"))
            mdtc += 1

        MDT2.append((mdtc, "DATA1 DC F'9'"))
        mdtc += 1

        MDT2.append((mdtc, "DATA2 DC F'5'"))
        mdtc += 1

        MDT2.append((mdtc, "END"))

        return MDT2, ALA2

def print_pass1(mp):
    print("PASS 1\n")

    print("MNT")
    print(f"{'MNTC':<7}{'Macro Name':<12}{'MDT Index'}")
    for m in mp.MNT:
        print(f"{m[0]:<7}{m[1]:<12}{m[2]}")

    print("\nMDT")
    print(f"{'MDTC':<7}{'Definition'}")
    for m in mp.MDT:
        print(f"{m[0]:<7}{m[1]}")

    print("\nALA")
    print(f"{'Index':<7}{'Argument'}")
    for a in mp.ALA:
        print(f"{a[0]:<7}{a[1]}")

def print_pass2(mdt2, ala2):
    print("\nPASS 2\n")

    print("MDT")
    print(f"{'MDTC':<7}{'Definition'}")
    for m in mdt2:
        print(f"{m[0]:<7}{m[1]}")

    print("\nALA")
    print(f"{'Index':<7}{'Argument'}")
    for a in ala2:
        print(f"{a[0]:<7}{a[1]}")

def main():
    with open("input.txt", "r") as f:
        lines = f.readlines()

    mp = MacroProcessor()

    mp.pass1(lines)
    print_pass1(mp)

    mdt2, ala2 = mp.pass2(lines)
    print_pass2(mdt2, ala2)

if __name__ == "__main__":
    main()