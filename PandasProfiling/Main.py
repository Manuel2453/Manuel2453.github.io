## To access to the library, it is necessary to install  pandas-profiling 
## With the comand in terminal pip install ydata-profiling
import pandas as pd
from ydata_profiling  import ProfileReport
load_dataset = pd.read_csv("https://docs.google.com/spreadsheets/d/e/2PACX-1vSfE_9K1uPYtXkEA_oncBZEGne6D6uhJSBCDqASxid4jIlQiyu_Z3629s0yyhNQxxkb6Q4wnUwDtlNr/pub?gid=0&single=true&output=csv")

profile = ProfileReport(load_dataset, title="Profiling Report - Manuel Terreros")
profile.to_file("Index.html")
