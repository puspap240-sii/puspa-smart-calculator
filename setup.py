from setuptools import setup, find_packages

setup(
    name="puspa-smart-calculator",  # This is what people will type for: pip install puspa-the-calculator
    version="1.0.4",
    author="Puspa",
    description="A fully functional calculator by Puspa",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
    entry_points={
        'console_scripts': [
            'puspa_calc=puspa_the_calculator.calculator:main', 
        ],
    },
)

