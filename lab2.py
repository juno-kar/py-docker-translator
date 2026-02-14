import googletrans as gt # type: ignore

def TransLate(str, lang):
    result = gt.Translator().translate(str, lang).text
    if (result):
        return result
    else: 
        print('Виникла помилка перекладу! Спробуйте ще раз з іншим текстом.')

def LangDetect(txt):
    result = gt.Translator().detect(txt)
    return result

def CodeLang(lang):
    lang = lang.lower()

    if len(lang) <= 2:
        try:
            for name, code in gt.LANGCODES.items():
                if code == lang:
                    result = name
            return result.capitalize()
        except ValueError:
            print('такого коду мови не існує! перевірте свої дані, перезапустіть програму і спробуйте ще раз.')
    
    elif len(lang) > 2:
        try: 
            for code, name in gt.LANGUAGES.items():
                if name == lang:
                    result = code
            return result
        except ValueError:
            print('такої мови не існує! перевірте свої дані, перезапустіть програму і спробуйте ще раз.')

print('ви хочете використати шаблон(введіть 0) чи ввести власні дані(введіть 1)?')
value = int(input())

if value == 0:
    txt = "Доброго дня. Як справи?"
    lang = "en"

elif value == 1:
    print('введіть ваш текст тут: ')
    txt = input()
    print('\nвведіть мову, на яку хочете перекласти - або назвою англійською, або в форматі ISO-639: ')
    lang = input()

else: print('ви ввели неправильне значення. перезапустіть програму і спробуйте ще раз.')

if CodeLang(lang):
    print(f"\nваш текст:\n{txt}")
    print(LangDetect(txt))
    print(f"\nперекладений текст:\n{TransLate(txt, lang)}")
    
else:
    print("Значення були введені неправильно.")
print("\nперевірка функції переведення коду в назву та навпаки:")
print(CodeLang(lang))
print(CodeLang("En"))
print(CodeLang("English"))