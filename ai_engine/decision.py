from openai import OpenAI

client = OpenAI()

def decide(step, result):
    output = result.stdout + result.stderr

    prompt = f"""
    Step: {step}
    Output:
    {output}

    Decide:
    CONTINUE / RETRY / STOP
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        decision = response.choices[0].message.content.strip()
    except:
        decision = "CONTINUE"

    print("AI Decision:", decision)
    return decision