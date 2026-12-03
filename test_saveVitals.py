from saveVitals import saveVitals

def main():
    vitals = {"temp":98.5,"sys":124,"dia":88,"pulse":85,"resp":15}
    print(saveVitals(vitals))

if __name__ == "__main__":
    main()
