from git import Repo

def scan(repo_path):
    repo = Repo(repo_path)
    issues = []
    for c in list(repo.iter_commits())[:10]:
        if "password" in c.message.lower():
            issues.append(c.hexsha[:7])
    return issues
