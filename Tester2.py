import ollama

message = [{"role": "system", "content": "You are an AI assistant"}]


while True:
    prompt = input('\nUSER: ')
    if prompt.lower() == "exit":
        break

    message.append({"role" : "user", "content" : prompt})

    response = ollama.chat(model = "llama3.2:1b", messages = message)
    result = response.message.content

    print (f"Vega: {result}")
    message.append({"role" : "assistant", "content" : result})

    # Tokens per Second calculation
    tokens_per_sec = response.eval_count / (response.eval_duration / 1e9)
    print(f"\nSpeed: {tokens_per_sec:.2f} tokens/sec\n")

    for object in response:
        print(object)
    print()
#   for chunk in response:
#       print(chunk["messages"]["content"], end = "", flush = True)

    # Second AI call. explanation of previos output
    inspection_message = [
        {
            "role" : "user",
            "content" : f"Explain the structure of the values in this python object: \n\n {str(response)}"
        }
    ]

    print("\n --- AI Inspector Explanation ---")

    response2 = ollama.chat(model = "llama3.2:1b", messages = inspection_message)

    print(response2.message.content)
