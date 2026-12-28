# Running the model on a Raspberry Pi 4 (4 GB)

General steps for running the Q4_K_M GGUF with llama.cpp. Adjust to your own deployment.

```bash
# 1. Build llama.cpp
sudo apt update && sudo apt install -y git build-essential cmake
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build
cmake --build build --config Release -j4

# 2. Get the model (check the exact file name on the Files tab of the Hugging Face repo)
mkdir -p ~/models
wget -O ~/models/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf \
  https://huggingface.co/WebDesigner019/lumina-ai-qwen2.5-1.5b/resolve/main/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf

# 3a. Try it in the terminal
./build/bin/llama-cli -m ~/models/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf \
  -p "Kak, apa itu bilangan rasional?" -n 300

# 3b. Or serve it to a web portal over the local network
./build/bin/llama-server -m ~/models/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf \
  --host 0.0.0.0 --port 8080 -c 1024
```

Tips for the 4 GB board: keep the context short (the `-c` flag), enable swap, and use active cooling to avoid
thermal throttling. Model page: https://huggingface.co/WebDesigner019/lumina-ai-qwen2.5-1.5b
