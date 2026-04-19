import tomllib

def oqish(config_fayl):
    try:
        with open(config_fayl, "rb") as fayl:
            sozlamalar = tomllib.load(fayl)
            return sozlamalar
    except FileNotFoundError:
        print("Fayl topilmadi")
        return None
    except tomllib.TOMLDecodeError:
        print("Fayl formati noto'g'ri")
        return None

config_fayl = "config.toml"
sozlamalar = oqish(config_fayl)
print(sozlamalar)
