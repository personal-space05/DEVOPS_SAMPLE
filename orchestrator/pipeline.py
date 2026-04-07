from executor.runner import run_step
from ai_engine.decision import decide

PIPELINE = [
    "checkout",
    "maven_build",
    "sonar",
    "pytest",
    "docker_build",
    "docker_push",
    "k8s_deploy"
]

def run_pipeline(repo, branch):
    context = {"repo": repo, "branch": branch}

    for step in PIPELINE:
        print(f"Running step: {step}")

        result = run_step(step, context)

        decision = decide(step, result)

        if decision == "STOP":
            print("Stopped by AI")
            break
        elif decision == "RETRY":
            print("Retrying...")
            run_step(step, context)