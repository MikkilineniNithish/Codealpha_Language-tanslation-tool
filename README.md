# Language Translator - English to Telugu

A simple desktop app to translate text between English and Telugu quickly, without opening browser tabs.

## Why I Built This

I needed a fast way to translate English and Telugu text while working on my projects. Instead of copying text into web translators every time, I decided to build a small desktop app that does it in seconds.

## What It Does

✅ Translate English to Telugu  
✅ Translate Telugu to English  
✅ Simple click-to-translate interface  
✅ Clear button to start fresh  

## How to Use

1. Download or clone this repo
2. Install Python 3.11 (if you don't have it)
3. Install the translation library:
   pip install deep-translator
4. Run the app:
   python main.py
5. A window will open. Pick your translation mode, type your text, and click Translate!

## Tech I Used

- Python - main language
- Tkinter - for the GUI (comes with Python)
- deep-translator - uses Google Translate API to actually do the translation

## Examples

English to Telugu:
- Input: "Hello, how are you?"
- Output: "హలో, మీరు ఎలా ఉన్నారు?"

Telugu to English:
- Input: "నీకేమైనా సమస్య ఉందా?"
- Output: "Do you have any problem?"

## Features

- Mode dropdown to switch between EN→TE and TE→EN
- Input validation (shows message if you try translating empty text)
- Clean interface with blue title bar
- Translate and Clear buttons
- Fixed window size so it looks the same on every screen

## Installation

Requirements:
- Python 3.11+
- deep-translator library

Setup:
git clone https://github.com/MikkilineniNithish/Codealpha_Language-tanslation-tool.git
cd Codealpha_Language-tanslation-tool
pip install deep-translator
python main.py

## File Structure

Codealpha_Language-tanslation-tool/
├── main.py          # The app code
└── README.md        # This file

## How It Works (Simple Explanation)

1. You open the app and see a window with a dropdown menu
2. You choose EN→TE or TE→EN
3. You type text in the input box
4. Click "Translate" button
5. The app sends your text to Google Translate API
6. The translation comes back and shows in the output box
7. Click "Clear" to start over

## What I Learned

- How to build a GUI with Tkinter
- How to use APIs for translation
- How to handle user input and validation
- File structure and GitHub basics

## Things I Could Add Later

- History of past translations
- Copy button to copy translated text
- Keyboard shortcuts (Ctrl+T to translate)
- Save translations to a file
- More languages (Hindi, Tamil, etc.)

## My Info

Name: M. Nithish  
Currently: B.Tech 3rd year, AI & ML at Kalasalingam University  
Project: CodeAlpha AI Internship - Task 1  
GitHub: @MikkilineniNithish

---

GitHub Repo: https://github.com/MikkilineniNithish/Codealpha_Language-tanslation-tool
