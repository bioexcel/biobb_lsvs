import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="biobb_lsvs",
    version="5.2.0",
    author="Biobb developers",
    author_email="genis.bayarri@irbbarcelona.org",
    description="biobb_lsvs is the Biobb module collection to perform virtual screening studies.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    keywords="Bioinformatics Workflows BioExcel Compatibility",
    url="https://github.com/bioexcel/biobb_lsvs",
    project_urls={
        "Documentation": "http://biobb-lsvs.readthedocs.io/en/latest/",
        "Bioexcel": "https://bioexcel.eu/",
    },
    packages=setuptools.find_packages(exclude=["docs", "test"]),
    package_data={"biobb_lsvs": ["py.typed"]},
    install_requires=["biobb_common==5.2.0"],
    python_requires=">=3.11",
    entry_points={
        "console_scripts": [
            "smina_run = biobb_lsvs.smina.smina_run:SminaRun.main",
        ]
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: MacOS :: MacOS X",
        "Operating System :: POSIX",
        "Operating System :: Unix",
    ],
)
