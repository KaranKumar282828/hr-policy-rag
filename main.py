"""Command-line demo of the HR Policy Assistant. Run with: python main.py"""

from hr_assistant.pipeline import build_hr_assistant, ask
from hr_assistant.logger import get_ignore


logger = get_ignore(__name__)

def main():
    logger.info("=== CLI run started ===")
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

        logger.info("=== CLI run finished ===")
        


if __name__ == "__main__":         
    main()

## to run a file from python we need to make a executable file and then we can run it from the command line.