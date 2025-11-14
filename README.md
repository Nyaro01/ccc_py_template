### Structure:
```
ccc_py_template
├── data        
│   ├── level1_input_folder
│   └── …
├── levels             
│   ├── __init__.py
│   ├── level1.py
│   └── … 
├── output
│   ├── level1_output_folder         
│   └── …
├──output_formater.py
└── README.md
```

#### Needed parts:
The part:
```py
from output_formater import generate_output
import os
```
is needed at the top of the level file
and the part: 
```py
if __name__ == "__main__":
    generate_output(os.path.splitext(os.path.basename(__file__))[0])
```
is needed at the end of the level file

as well as a folder in **.\data** with the same name as the **level.py** in **.\levels**

to generate the output you just run the according **level.py**


#### Extra
the level0.py is basicly just an example how it works