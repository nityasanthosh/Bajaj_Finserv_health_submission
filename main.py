from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import re

app = FastAPI()

class InputData(BaseModel):
    data: List[str]

@app.post("/bfhl")
def process_array(input_data: InputData):
    try:
        arr = input_data.data
        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_chars = []
        total_sum = 0

        for item in arr:
            if re.fullmatch(r"-?\d+", item):  
                num = int(item)
                if num % 2 == 0:
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)
                total_sum += num
            elif item.isalpha():  
                alphabets.append(item.upper())
            else:  
                special_chars.append(item)

        
        concat_string = ""
        rev = "".join(alphabets)[::-1]
        for i, ch in enumerate(rev):
            concat_string += ch.upper() if i % 2 == 0 else ch.lower()

        response = {
            "is_success": True,
            "user_id": "nitya_santhosh_22012004",   
            "email": "nityasanthosh2004@gmail.com",          
            "roll_number": "22BHI10094",         
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_chars,
            "sum": str(total_sum),  
            "concat_string": concat_string
        }
        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
