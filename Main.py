import ollama

message = [{"role" : "system", "content" : "You are an AI assistant"}]

def open_calc():
    '''Opens a Calculator enviroment within the terminal'''
    num1 = int(input("enter num 1: "))
    num2 = int(input("enter num 2: "))
    return f"The sum of {num1} and {num2} is {num1 + num2}"

available_func = {
    "open_calc" : open_calc
}

while True:
    prompt = input("\nUser: ")
    if prompt.lower() == "exit":
        break

    message.append({"role" : "user", "content" : prompt})

    response = ollama.chat(model = "llama3.2:1b", messages = message, stream = False, tools = [open_calc])

    message.append(response.message)

    if response.message.tools_calls:

        for tool in response.message.tools_calls:
            func_name = tool.function.name
            func_arg = tool.function.arguments

            print(f"[System: VEGA is excecuting '{func_name}' with args '{func_arg}'...")

            func_to_call = available_func[func_name]
            tool_output = func_to_call(**func_arg)

            message.append({
                    "role" : "tool",
                    "content" : str(tool_output),
                    "tool_name" : func_name
                })

        finishing_response = ollama.chat(model, messages = message, stream = True)

        reply = ""
        print("VEGA: ")
        for chunk in finishing_response:
            block = chunk.message.content
            reply += block
            print(block, end = "", flush = True)

        message.append({"role" : "assistant", "content" : reply})

    else:
        reply = response.content.message
        message.append({"role" : "assistant", "content" : reply})
        print(f"VEGA: {reply}") #when printing reply like this, VEGA: prints right next to the reply, otherwise VEGA: is printed obove the reply, how do I make VEGA: print correctaly where its side by side with the reply






