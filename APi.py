import requests 
def get_random_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    if response.status_code == 200:
        print("Full JSON Response:{response.json}")


        joke_data  = response.json()
        return f"{joke_data['setup']} - {joke_data['punchline']}"
    else:
        return "Failure to retrieve joke"
def main():
  print("WELCOME TO THE RANDOM JOKE GENERATOR")
  while True:
    user_input = input("Press Enter to get a new joke or press 'q'/'exit' to quit:").strip().lower()


    if user_input in ("q","exit"):
       print("Goodbye")
       break
    
    joke = get_random_joke()
    print(joke)

if __name__ == "__main__":
    main()