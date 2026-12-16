import argostranslate.package as package
import argostranslate.translate as translate

languages = [
    "ar", "bn", "zh", "nl", "fr", "de", "hi",
    "id", "it", "ja", "ko", "pl", "pt", "ru",
    "es", "sw", "sv", "th", "tr", "ur", "vi"
]

available = package.get_available_packages()

installed_pairs = {
    (lang.code, translation.to_lang.code)
    for lang in translate.get_installed_languages()
   for translation in lang.translations_to
}

for code in languages:
    if (code, "en") in installed_pairs:
        print(code, "already installed")
        continue

    model = next(
        (p for p in available
         if p.from_code == code and p.to_code == "en"),
        None
    )

    if model:
        print("Installing", code, "to English...")
        package.install_from_path(model.download())
        print("Completed:", code)
    else:
        print("Model not found:", code)

print("All reverse models checked!")