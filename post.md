I tried vibecoding for physics simulations by implementing Rayleigh-Sommerfeld diffraction in Python.
I decided to go for an optimized version described in the paper below, to test if the model can read the paper and translate it into proper code. I used first an LLM to translate the paper into a text prompt, that the CLI tool can interpret.

The result is more impressive than I expected:
- Test cases were coded correctly with little input.
- The LLM chose the correct scipy functions.
- No extra code, it writes the code for only what was asked.

The issues:
- You can quickly hit the usage limits, even with simple tasks.
- Part of the algorithm was conceptually wrong, I couldn't convince the LLM to fix it even after noticing the mistake.
- It struggles with troubleshooting when there are no explicit error codes.

I think it's incredible that an LLM can read a paper with advanced math and successfully write 95% of the code. Sure, it had some bugs, but I got what I wanted in record time, even accounting for the troubleshooting. I recommend you try these tools for yourself.

The best "vibecoding" tools seem to be the CLI tools: they are cheaper, you don't have to switch IDE and it's easy to learn the commands. Cursor and Windsurf are meant to replace your IDE, which can be an inconvenience.

LLM used to convert paper to prompt: Gemini 2.5 Pro
Tool for generating the code: gemini-cli
Paper used: https://doi.org/10.1364/AO.45.001102
The idea of using FFT-DI came from this optics library: https://github.com/optbrea/diffractio
Generated code: https://github.com/jsqn/vibe-FFT-DI
