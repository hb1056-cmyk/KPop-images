#!/usr/bin/env python3
"""Emit the style-5 Gemini prompt set for girls-generation-blueprint.

    python3 gen/build_prompts.py

Thin entry point: all composition and audit logic lives in gen_scenes.py
(this project's compose()/audit() are text-only checks, since style-5 has
no reserved-colour system to split out into its own module the way styles
1-3's clause-subtraction machinery needed).
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_scenes

if __name__ == "__main__":
    sys.argv.append("--write")
    gen_scenes.main()
