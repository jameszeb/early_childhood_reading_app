# This is a sample Python script.
import tempfile
from pathlib import Path

import openai
import webbrowser

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def create_ai_reading_book():
    letter_to_learn = input("Please enter a letter{s) that you want to read in a short book that has many words beginning with that letter(s): ")
    book_topic = input("Please enter the topic you would like to read about (Unicorns, Dump trucks, Horses, Candy people: ")
    print('Please wait ...\n\n')
    client = openai.OpenAI()
    response = client.responses.create(model= 'gpt-6.2-astra',input =f'Create a short children\'s story that '
                                f'contains many words beginning with the letter(s) {letter_to_learn} and the topic {book_topic}')

    return response

def print_to_webpage(response):
    html_content = f'<html><script src= \'script.js\'></script><body>{response.output_text}</body></html>'


    with tempfile.NamedTemporaryFile('w',suffix='.html', delete=False) as temp_file:
        temp_file.write(html_content)
        file_path = Path(temp_file.name)
        webbrowser.open_new_tab(file_path.as_uri())





# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    response = create_ai_reading_book()
    print(response.output_text)
    print_to_webpage(response)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
