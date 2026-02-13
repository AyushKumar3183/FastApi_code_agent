import os
import subprocess
from schemas import Project, ValidationResult


class Validator:

    async def validate(self, project: Project) -> ValidationResult:
        base_path = f"/tmp/{project.name}"

        os.makedirs(base_path, exist_ok=True)

        # Write files
        for file in project.files:
            file_path = os.path.join(base_path, file.path)
            os.makedirs(os.path.dirname(file_path), exist_ok=True)

            with open(file_path, "w") as f:
                f.write(file.content)

        try:
            # Simple syntax validation
            result = subprocess.run(
                ["python", "-m", "py_compile", f"{base_path}/app/main.py"],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                return ValidationResult(
                    status="failure",
                    error=result.stderr
                )

            return ValidationResult(status="success")

        except Exception as e:
            return ValidationResult(
                status="failure",
                error=str(e)
            )
