import subprocess

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def run_step(step, context):
    if step == "checkout":
        return run(f"git clone {context['repo']} repo")

    elif step == "maven_build":
        return run("cd repo && mvn clean install")

    elif step == "sonar":
        return run("cd repo && mvn sonar:sonar")

    elif step == "pytest":
        return run("cd repo && pytest")

    elif step == "docker_build":
        return run("docker build -t myapp ./repo")

    elif step == "docker_push":
        return run("docker push myapp")

    elif step == "k8s_deploy":
        return run("kubectl apply -f k8s/")