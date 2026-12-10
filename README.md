# IT4200 Final

A small Flask API that returns Pokemon data as JSON.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app

```bash
python app.py
```

The API runs at http://127.0.0.1:8000/

## Run the tests

```bash
pytest
```

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/` | Welcome message and list of endpoints |
| GET | `/pokemon` | All Pokemon, optionally filtered with `?type=` |
| GET | `/pokemon/bug` | All Bug type Pokemon |
| GET | `/pokemon/<id>` | One Pokemon by id |
| GET | `/pokemon/name/<name>` | One Pokemon by name |
| GET | `/pokemon/<id>/evolution` | Evolution chain starting at that Pokemon |
| GET | `/pokemon/<id>/stats` | Base stats and stat total |
| GET | `/types` | Every type in the dataset |
| GET | `/areas` | Every region and its towns |
| GET | `/areas/<region>` | One region and its towns |
| GET | `/random` | A random Pokemon |
| GET | `/battle?first=<id>&second=<id>` | Compare two Pokemon by stat total |
| POST | `/pokemon` | Add a Pokemon |

## Final Exam Improvements

### Environment Setup

- Configured the fork and upstream Git remotes.
- Created a Python virtual environment.
- Installed the application dependencies.

### Baseline Testing

- Executed the original pytest test suite.
- Total tests: 34
- Passed: 32
- Failed: 2
- Identified secondary type filtering and case-insensitive lookup defects.

### Task 1 - Merge Conflict

- Created two independent branches: task1-setup and task1-testing.
- Modified README.md independently on both branches.
- Merged both branches into main.
- Resolved the resulting merge conflict by retaining both contributions.
- Committed the resolved merge.

### Task 2 - Semantic Versioning

Implemented semantic versioning using MAJOR.MINOR.PATCH.

- v1.0.0: Initial application baseline.
- MAJOR: Breaking changes.
- MINOR: Backward-compatible features.
- PATCH: Backward-compatible bug fixes.

#### v1.0.1 - Patch Release

Fixed three backward-compatible application defects:

- Pokemon type filtering now checks primary and secondary types.
- Pokemon name lookup is now case-insensitive.
- Fixed the Bug endpoint referencing an incorrect dictionary key.

Verification:

- All 34 original unit tests passed.
- The Bug endpoint returned HTTP 200 and eight Pokemon.
- Incremented the PATCH version from v1.0.0 to v1.0.1.

### Task 3 - More Semantic Versioning

#### v1.1.0 - Minor Release

- Added GET /status as an application health check endpoint.
- Returns HTTP 200 with {"status": "ok"}.
- Provides a health check for Docker and Terraform deployments.
- Preserves compatibility with existing API endpoints.
- Verified that all 34 original tests still pass.
- Incremented the MINOR version from v1.0.1 to v1.1.0.

### Task 4 - Unit Tests

Created test/test_improvements.py to expand automated testing.

Added 12 new tests covering:

- Application health check endpoint.
- Bug-type Pokemon endpoint.
- Consistency between Bug endpoint and type filtering.
- Case-insensitive Pokemon name lookup.
- Case-insensitive secondary type filtering.
- Total statistics helper function.
- Pokemon ID lookup helper function.
- Parameterized tests using pytest.

Verification:

- Original baseline: 32 passed, 2 failed.
- After bug fixes: 34 passed, 0 failed.
- Expanded test suite: 46 passed, 0 failed.
- Preserved all original tests.

Run the complete test suite:

    python -m pytest -v


### Task 5 - GitHub Workflow

Implemented continuous integration using GitHub Actions.

Workflow: .github/workflows/python-ci.yml

- Automatically runs on pushes to main.
- Automatically runs on pull requests targeting main.
- Supports manual workflow execution.
- Uses an Ubuntu GitHub-hosted runner.
- Configures Python 3.14.
- Installs application dependencies.
- Executes the complete pytest test suite.
- Fails the workflow if any test fails.
- Uses read-only repository permissions.


### Task 6 - Update GitHub Workflow

Enhanced the existing Python CI workflow with:

- Python 3.13 and 3.14 test matrix.
- Pip dependency caching.
- Python syntax validation using compileall.
- Dependency compatibility validation using pip check.
- Automated semantic version calculation and Git tagging.
- Manual selection of PATCH, MINOR, or MAJOR releases.
- Release job requires successful completion of all test jobs.
- Release concurrency control.
- Write permissions restricted to the release job.
- Pull requests cannot trigger release tagging.

To create an automated release, open GitHub Actions,
select Python CI, choose Run workflow, and select the
desired semantic version increment.


### Task 7 - Dockerfile

Containerized the Pokemon API using Docker.

- Created a Dockerfile using python:3.14-slim.
- Installed application dependencies.
- Configured the application working directory.
- Configured a non-root container user.
- Exposed application port 8000.
- Added a Docker HEALTHCHECK using GET /status.
- Created .dockerignore to exclude unnecessary files.
- Configured Flask to run without debug mode.

Build the Docker image:

    docker build -t pokemon-api:1.1.0 .

Run the application:

    docker run -d --name pokemon-api -p 8000:8000 pokemon-api:1.1.0

Verify the application:

    curl http://localhost:8000/status
    curl http://localhost:8000/pokemon/25

Successfully built the Docker image and verified both
endpoints from a running container.


### Task 8 - Terraform

Implemented Infrastructure as Code using Terraform.

Configuration files:

- terraform/main.tf
- terraform/variables.tf
- terraform/outputs.tf
- terraform/.terraform.lock.hcl

Features:

- Configured the kreuzwerker Docker provider.
- Referenced the locally built Pokemon API Docker image.
- Defined configurable application container resources.
- Implemented input variables and instance count validation.
- Configured restart policies and port mappings.
- Created outputs for application URLs and container names.
- Excluded Terraform state and provider binaries from Git.
- Committed the provider dependency lock file.

Verification:

- terraform fmt completed successfully.
- terraform init completed successfully.
- terraform validate completed successfully.
- terraform plan confirmed one application container to create.


### Task 9 - Terraform Run Our App

Successfully deployed one Pokemon API instance using Terraform.

Deployment:

    docker build -t pokemon-api:1.1.0 .
    terraform -chdir=terraform init
    terraform -chdir=terraform apply -auto-approve -var="instance_count=1"

Verification:

- Terraform successfully created one application container.
- Container name: pokemon-terraform-1
- Application URL: http://localhost:8001
- GET /status returned HTTP 200.
- GET /pokemon/25 returned Pikachu.
- Verified Terraform-managed resources using terraform state list.
- Verified the running container using docker ps.

Deployment evidence: evidence/task9-deployment.txt


### Task 10 - Terraform Run Two Apps

Scaled the Terraform-managed Pokemon API deployment
from one application instance to two.

- Configured instance_count = 2 in terraform/terraform.tfvars.
- Used Terraform count to provision multiple containers.
- Preserved the existing application instance.
- Created a second independent application container.
- Assigned unique host ports to prevent conflicts.
- Verified both containers were running simultaneously.
- Successfully tested health and Pokemon endpoints on both.

Application instances:

| Container | Application URL |
|---|---|
| pokemon-terraform-1 | http://localhost:8001 |
| pokemon-terraform-2 | http://localhost:8002 |

Deployment evidence: evidence/task10-deployment.txt

Reproduce the deployment:

    docker build -t pokemon-api:1.1.0 .
    terraform -chdir=terraform init
    terraform -chdir=terraform apply -auto-approve

On Docker Desktop, if needed, configure the Docker endpoint:

    export DOCKER_HOST="$(docker context inspect --format '{{.Endpoints.docker.Host}}')"

Scale back to one instance:

    terraform -chdir=terraform apply -var="instance_count=1"

Remove the infrastructure:

    terraform -chdir=terraform destroy


## Final Verification Summary

All ten rubric tasks have been implemented and documented.

- Successfully resolved a Git merge conflict.
- Implemented semantic versioning with three annotated tags.
- Fixed three application defects.
- Added a health check endpoint.
- Expanded the test suite from 34 to 46 tests.
- All 46 unit tests passed.
- Implemented and enhanced GitHub Actions CI.
- Verified six successful GitHub Actions workflow runs.
- Successfully built and tested the Docker image.
- Initialized and validated Terraform configuration.
- Deployed one application and scaled to two applications.
- Both application containers reported healthy.
- Verified both application instances using HTTP requests.
- Final Terraform plan confirmed no infrastructure changes required.

### Deployment Environment

Docker Desktop on macOS with Terraform's Docker provider.

Before running Terraform on Docker Desktop, configure
the Docker socket in the current terminal:

    export DOCKER_HOST="$(docker context inspect --format '{{.Endpoints.docker.Host}}')"

### Evidence

- evidence/task9-deployment.txt
- evidence/task10-deployment.txt
- Git commit history
- Semantic version tags
- GitHub Actions workflow history

