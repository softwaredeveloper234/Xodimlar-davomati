import json
import os
from datetime import datetime

FAYL = "davomat.json"


class Xodim:
    def __init__(self, ism, lavozim, davomat=None):
        self.ism = ism
        self.lavozim = lavozim
        self.davomat = davomat or {}  # {"2026-12-21": "keldi"}

    def belgilash(self, holat):
        bugun = datetime.now().strftime("%Y-%m-%d")
        self.davomat[bugun] = holat

    def lugatga(self):
        return {"ism": self.ism, "lavozim": self.lavozim, "davomat": self.davomat}


class DavomatTizimi:
    def __init__(self):
        self.xodimlar = []
        self.yuklash()

    def yuklash(self):
        if os.path.exists(FAYL):
            with open(FAYL, "r", encoding="utf-8") as f:
                self.xodimlar = [Xodim(**x) for x in json.load(f)]

    def saqlash(self):
        with open(FAYL, "w", encoding="utf-8") as f:
            malumot = [x.lugatga() for x in self.xodimlar]
            json.dump(malumot, f, ensure_ascii=False, indent=4)

    def xodim_qoshish(self):
        ism = input("Ism: ").strip()
        lavozim = input("Lavozim: ").strip()
        if not ism or not lavozim:
            print("Ism va lavozim bo'sh bo'lmasligi kerak!")
            return
        self.xodimlar.append(Xodim(ism, lavozim))
        self.saqlash()
        print("Xodim qo'shildi.")

    def royxat(self):
        if not self.xodimlar:
            print("Xodimlar yo'q.")
            return False
        for i, x in enumerate(self.xodimlar, 1):
            print(f"{i}. {x.ism} - {x.lavozim}")
        return True

    def tanlash(self):
        if not self.royxat():
            return None
        try:
            raqam = int(input("Xodim raqami: "))
            if raqam < 1:
                raise IndexError
            return self.xodimlar[raqam - 1]
        except (ValueError, IndexError):
            print("Noto'g'ri raqam!")
            return None

    def davomat_belgilash(self):
        xodim = self.tanlash()
        if xodim is None:
            return
        tanlov = input("1 - Keldi, 2 - Kelmadi, 3 - Kechikdi: ")
        holatlar = {"1": "keldi", "2": "kelmadi", "3": "kechikdi"}
        if tanlov not in holatlar:
            print("Noto'g'ri tanlov!")
            return
        xodim.belgilash(holatlar[tanlov])
        self.saqlash()
        print("Davomat saqlandi.")

    def hisobot(self):
        xodim = self.tanlash()
        if xodim is None:
            return
        print(f"\n--- {xodim.ism} ---")
        for sana, holat in xodim.davomat.items():
            print(f"{sana}: {holat}")
        holatlar = list(xodim.davomat.values())
        print(f"Keldi: {holatlar.count('keldi')}, "
              f"Kelmadi: {holatlar.count('kelmadi')}, "
              f"Kechikdi: {holatlar.count('kechikdi')}")

    def ochirish(self):
        xodim = self.tanlash()
        if xodim is None:
            return
        self.xodimlar.remove(xodim)
        self.saqlash()
        print("Xodim o'chirildi.")


def main():
    tizim = DavomatTizimi()
    amallar = {
        "1": tizim.xodim_qoshish,
        "2": tizim.royxat,
        "3": tizim.davomat_belgilash,
        "4": tizim.hisobot,
        "5": tizim.ochirish,
    }

    while True:
        print("\n===== DAVOMAT =====")
        print("1. Xodim qo'shish")
        print("2. Xodimlar ro'yxati")
        print("3. Davomat belgilash")
        print("4. Hisobot")
        print("5. Xodimni o'chirish")
        print("0. Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "0":
            break
        elif tanlov in amallar:
            amallar[tanlov]()
        else:
            print("Noto'g'ri tanlov!")


if __name__ == "__main__":
    main()
