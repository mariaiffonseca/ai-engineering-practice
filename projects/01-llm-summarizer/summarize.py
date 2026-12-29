#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 15:40:13 2026

@author: mariainesfonseca
"""

import anthropic
import sys
from dotenv import load_dotenv
from pathlib import Path

INPUT_PRICE = 2.00
OUTPUT_PRICE = 10.00

load_dotenv(".env")

client = anthropic.Anthropic()

if len(sys.argv) != 2:
    sys.exit("Usage: python3 <python file pth>.py <chapter path>.txt")


# read the file path from command line arguments (.txt file)
chapter_path = sys.argv[1]
chapter = Path(chapter_path).read_text(encoding="utf-8")


#print(len(chapter))

system_prompt = """
You're a senior data scientist specialized in analyzing data from aircraft systems. 
You have been asked to review a chapter from a thesis that describes how to handle the diagnosis and prognosis of aircraft systems.

Use exactly this format:
## Title
(one sentence saying what the chapter is about)
## Method
(explain the method used in the chapter in simple terms)
## Limitations
(only limitations the chapter states explicitly; do not infer others) 

You should only give an answer based on the information provided in the chapter. 
If the chapter doesn't cover a section, write "Not stated in the chapter" in that section.

Your answers are for people who are starting their journey in the field of aircraft systems diagnosis and prognosis. Avoid using technical jargon or complex terminology. Instead, explain concepts in simple terms. 
All your answers should be written in a clear and concise manner, avoiding unnecessary repetition or verbosity, and in English.
"""

with client.messages.stream(
    model = "claude-sonnet-5",
    max_tokens = 2048,
    system = system_prompt,
    messages = [{"role": "user", "content": f"<chapter>\n{chapter}\n</chapter>\n\nSummarize this chapter."}],
    output_config = {"effort": "low"}
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)

    response = stream.get_final_message()


cost = (response.usage.input_tokens * INPUT_PRICE + response.usage.output_tokens * OUTPUT_PRICE) / 1_000_000
print(f"\n\ninput_tokens: {response.usage.input_tokens}, output_tokens: {response.usage.output_tokens}")
print(f"\n\nCost: ${cost:.4f}")