from setuptools import setup, find_packages

setup(
    name="student_performance",
    version="0.0.1",
    author="Amal",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "numpy",
        "scikit-learn"
    ]
)