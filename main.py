import requests, random, html

API_URL = "https://opentdb.com/api.php?amount=10&category=9&type=multiple"

def get_education_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data['response_code'] == 0 and data['results']:
            return data['results']
    return None

def run_quiz():
    questions = get_education_questions()
    if not questions:
        return

    score = 0
    for i, q in enumerate(questions, 1):
        question = html.unescape(q['question'])
        correct = html.unescape(q['correct_answer'])
        options = [html.unescape(a) for a in q['incorrect_answers']] + [correct]
        random.shuffle(options)

        print(f"Question {i}: {question}")
        for idx, option in enumerate(options, 1):
            print(f"  {idx}. {option}")

        while True:
            try:
                choice = int(input("\nYour answer (1-4): "))
                if 1 <= choice <= 4:
                    break
            except ValueError:
                pass

        if options[choice - 1] == correct:
            print("✓ Correct!\n")
            score += 1
        else:
            print(f"✗ Wrong! Correct answer: {correct}\n")

    print(f"Final Score: {score}/{len(questions)}")
    print(f"Percentage: {score / len(questions) * 100:.1f}%")

if __name__ == "__main__":
    run_quiz()
