class XmlWriter:
    def save(self, filename, frequencies, wavelengths, rcs_values):
        with open(filename, "w", encoding="utf-8") as file:
            file.write('<?xml version="1.1" encoding="UTF-8" ?>\n')
            file.write("<data>\n")
            self.write_group(file, "frequencydata", "f", frequencies)
            self.write_group(file, "lambdadata", "lambda", wavelengths)
            self.write_group(file, "rcsdata", "rcs", rcs_values)
            file.write("</data>\n")

    def write_group(self, file, group, tag, values):
        file.write(f"    <{group}>\n")
        for value in values:
            file.write(f"        <{tag}>{value}</{tag}>\n")
        file.write(f"    </{group}>\n")
