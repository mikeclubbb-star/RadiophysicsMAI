class ParameterReader:
    def read(self, filename, variant):
        with open(filename, encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue

                number, diameter, f_min, f_max = line.split()
                if int(number) == variant:
                    return float(diameter), float(f_min), float(f_max)

        raise ValueError(f"Вариант {variant} не найден")
