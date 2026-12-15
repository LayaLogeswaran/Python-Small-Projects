color = input("Enter hexadecimal colour: ")
color = color.lstrip("#")
r = int(color[0:2], 16)
g = int(color[2:4], 16)
b = int(color[4:6], 16)
r = 255 - r
g = 255 - g
b = 255 - b
inverted = "#{:02X}{:02X}{:02X}".format(r, g, b)
print("Inverted hexadecimal:", inverted)