from setuptools import setup, find_packages

setup(    
    packages=find_packages(),           
    install_requires=[],                
    extras_require={
        "dev": ["pytest"],            
    },
    python_requires=">=3.8",            
)
