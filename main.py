"""Command-line demo of the HR Policy Assistant. Run with: python main.py"""

from hr_assistant.pipeline import build_hr_assistant, ask

def main():
    print("Building the HR policy assistant...")

    agent = build_hr_assistant()
    print("Assistant ready!\n")


    demo_questions = [
        "How many paid annual leave days do i get?"
        "What is the notice period during probation?",
        "Can I work from home every day?",
    ]


    
    for question in demo_questions:
        print("=" * 60)
        print("QUESTION:", question)
        print("-" * 60)
        answer = ask(agent, question)
        print("ANSWER:", answer)
        print("=" * 60)
        print()
        


if __name__ == "__main__":         
    main()

## to run a file from python we need to make a executable file and then we can run it from the command line.