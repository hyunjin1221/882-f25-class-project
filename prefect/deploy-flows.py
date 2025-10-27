from prefect import flow

if __name__ == "__main__":
    flow.from_source(
        source="https://github.com/hyunjin1221/882-f25-class-project.git",
        entrypoint="prefect/flows/hello-world.py:simple_flow",
    ).deploy(
        name="882-fall25",
        work_pool_name="jin-pool1",
        job_variables={"env": {"JIN": "loves-to-code"},
                       "pip_packages": ["pandas", "requests"]},
        tags=["prod"],
        description="Basic Hello World",
        version="1.0.0",
    )