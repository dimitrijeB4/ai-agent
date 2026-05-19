import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from call_function import available_functions, call_function
import prompts

def main():
    print("Hello from ai-agent!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Could not find the api key")
    
    user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    user_prompt=args.user_prompt
    verbose_flag = args.verbose
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    prompt = prompts.system_prompt
    for _ in range(20):
        response = client.models.generate_content(model="gemini-2.5-flash", contents= messages, config=types.GenerateContentConfig(tools=[available_functions],system_instruction=prompt,temperature=0),)
        for candidate in response.candidates:
            messages.append(candidate.content)
        if response.function_calls != None:
            function_responses =[]
            for item in response.function_calls:
                function_call_result = call_function(item,verbose_flag)
                if (
                        not function_call_result.parts
                        or not function_call_result.parts[0].function_response
                        or not function_call_result.parts[0].function_response.response
                ):
                    raise RuntimeError(f"Empty function response for {item.name}")
                if verbose_flag:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                function_responses.append(function_call_result.parts[0])
            messages.append(types.Content(role="user", parts=function_responses))
        else:
            if verbose_flag:
                print("User prompt: ",user_prompt)
                print("Prompt tokens: ",response.usage_metadata.prompt_token_count)
                print("Response tokens: ",response.usage_metadata.candidates_token_count)
                print("Response:")
            print(response.text)
            return
    print("Agent failed to produce a final response after 20 iterations")    
            
        

if __name__ == "__main__":
    main()
