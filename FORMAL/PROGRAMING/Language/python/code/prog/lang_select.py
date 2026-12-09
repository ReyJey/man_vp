import sys

# !!! Refactor
lang_dict = {
    "English": "Hello",
    "Arabic": "!ًمرحبا",
    "Ukrainian": "Привіт",
    "French": "Bonjour",
    "Japaneese": "こんにちは",
}

selected_lang = input(f"Select one of the langauges:\n{lang_dict.keys()}\n")

result = lang_dict[selected_lang]
if result:
    print(result)
else:
    print("Unknown")


# !!! Not factored
# lang_list = [
#     "English",
#     "Arabic",
#     "Ukrainian",
#     "French",
#     "Japaneese"
# ]
#
# selected_lang = input(f"Select one of the langauges:\n{lang_list}\n")
#
# # validate input
# if selected_lang not in lang_list:
#     print(f"{selected_lang} not in the list")
#     sys.exit(1)
#
# if selected_lang.lower() == "Ukrainian".lower():
#     print("Привіт!")
# elif selected_lang.lower() == "Arabic".lower():
#     print("!ًمرحبا")
# elif selected_lang.lower() == "English".lower():
#     print("Hello!")
# elif selected_lang.lower() == "French".lower():
#     print("Bonjour!")
# elif selected_lang.lower() == "Japaneese".lower():
#     print("こんにちは")
# else:
#     print("Unknown")


# ---------------------------------- #
# !!! Pattern Matching Example
# lang_list = [
#     "English",
#     "Arabic",
#     "Ukrainian",
#     "French",
#     "Japaneese"
# ]
#
# selected_lang = input(f"Select one of the langauges:\n{lang_list}\n", )
# output_hello = None
#
# match selected_lang.lower():  # v3.10.0
#     case "english": output_hello = "Hello"
#     case "arabic": output_hello = "!مرحبا"
#     case "ukrainian": output_hello = "Привіт!"
#     case "french": output_hello = "Bonjour!"
#     case "japaneese": output_hello = "こんにちは"
#     case _:
#         pass
#
# if not output_hello:
#     print("Unknown choise")
#     sys.exit(1)
#
# print(output_hello)
