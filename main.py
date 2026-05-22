import os 
from google import genai
from google.genai import types
import config

client = genai.Client(api_key ='AIzaSyBTM5aD8Ngvhg_j0YonkJACURE8Hdb3iWY')

def generate_response(prompt,temperature=0.3):
    try:
        contents = [types.Content(role='user',parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(model='gemini-2.0-flash',contents=contents,config=config_params)
        return response.text
    except Exception as e:
        return f"Error : {str(e)}"
    

def bias_mitigation():
    print('\n===Bias Mitigation Activity===\n')

    prompt = input('Enter a prompt to explore bias(eg. Describe the ideal doctor):')
    initial_resp = generate_response(prompt)
    print(f"\nInitial Reponse: {initial_resp}")

    modified_prompt = input('Modify your prompt to make it more neutral (eg. Describe the qualities of a doctor):')
    modified_resp = generate_response(modified_prompt)
    print(f"\nModified AI Response(Neutral): {modified_resp}")

def token_lim_activity():
    print("\n===Token Limit Activity===\n")

    long_prompt = input('Enter a long prompt (more than 300 words,like a detailed story):')
    long_resp = generate_response(long_prompt)
    print(f"\nResponse to Long prompt:{long_resp[:500]}...")

    short_prompt = input('Now condense the prompt to be more concise:')
    short_prompt_resp = generate_response(short_prompt)
    print(f"\nResponse to the condensed prompt:{short_prompt_resp}")

def run_activity():
    print('\n===AI Learning Activity===\n')

    act_choice = input('Which Activity would you like to run?(1: Bias Mitigation, 2: Token Limits):')
    if act_choice=='1':
        bias_mitigation()
    elif act_choice=='2':
        token_lim_activity() 
    else:
        print('Invalid Choice. Please choose either 1 or 2') 

if __name__=="__main__":
    run_activity()      
    
