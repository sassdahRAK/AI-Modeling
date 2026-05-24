> # File structure
AI-Modeling <br>
├── Basic API <br>  
│   └── save_keys.py <br>
├── Fast API <br>
│   ├── __pycache__ <br>
│   │   └── fast_api_endpoints.cpython-314.pyc <br>
│   └── fast_api_endpoints.py <br>
└── README.md <br>


# Research Question
>-> How to auto create file structure <br>
```brew install tree```<br>
```tree  #mac``` <br>
```tree /f /a #window``` <br>

>-> How to make add protect layer for passing api key
```1. create .env and pass 'API_KEY = "your api key" into .env file``` <br>
```2. in your python work place file: from dotenv import load_dotenv``` <br>
```3. create var: api_key = os.getenv("API_KEY")``` <br>
```4. print(api_key) -> you can use ur api key anny where``` <br>
```5. the second protect layer don't push ur .env file to git``` <br>
```   - create your .gitignore: inside .gitignore write '.env'``` <br>

>-> If api work in postman but fail in browser. how would you troubleshoot this issue?
> https://www.google.com/search?q=If+api+work+in+postman+but+fail+in+browser+how+would+you+troubleshoot+this+issue&rlz=1C5CHFA_enKH1081KH1081&oq=If+api+work+in+postman+but+fail+in+browser+how+would+you+troubleshoot+this+issue&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQIRiPAtIBCDgxMjJqMGo3qAIAsAIA&sourceid=chrome&ie=UTF-8

# Fast API
>-> what is fast API?  <br>
```fastAPI is a modern, high-performance web framework used for building APIs (Application Programming Interfaces) with Python. It is designed to be fast to code, efficient to run, and easy for developers to learn.``` <br>
> Link: https://fastapi.tiangolo.com/  <br>
>-> How to run fast api file  <br>
```go to file directory```  <br>
```python3 -m uvicorn fast_api_endpoin:app --reload```  <br>

# Configureation file for machine learning pipline
>-> Why yaml not json? <br>
```1. easier 2. support cross platform 3. for python lover``` <br>

# Referrence
>-> How to write file structure in .md: 
> https://www.google.com/search?q=how+to+write+file+structure+in+md&rlz=1C5CHFA_enKH1081KH1081&oq=how+to+write+file+structure+in+md&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQIRigATIHCAIQIRigATIHCAMQIRigATIHCAQQIRigATIHCAUQIRiPAjIHCAYQIRiPAtIBCDkwNzZqMGo3qAIIsAIB8QW2tYW1YfPtQQ&sourceid=chrome&ie=UTF-8

# Video
>->How to run ai in local 'airLLM'<br>
> https://vt.tiktok.com/ZSxSSvJ3m/

>-> How professional way to pass API key (.env)<br>
> https://vt.tiktok.com/ZSxSSvJ3m/

>-> 

>-> 

# AirLLM

