excuse = "I never pick up street furniture, and you stood so perfectly still at your stop that I mistook you for the sign and rolled on."

with open("entry.txt", "w", encoding="utf-8") as handle:
    handle.write(excuse + "\n")
