from flask import Flask, render_template, request
import os
import pandas as pd
from src.validators.null_zero_check import check_null_zero
from src.validators.autoSchema import schema_detect
from src.validators.countRecords import count_record
from src.validators.DateFormateChecker import date_format_invalid
from src.validators.dulicateData import duplicate

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)




@app.route("/", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        file = request.files.get("file")

        if not file or file.filename == "":
            return "No file selected"


        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)

        # 3️⃣ Read CSV

        #column = ["patient_id", "service_date", "procedure_code"]
        column = ["HCP_ID", "Last_Interaction_Date"]
        group_col = column[0]

        date_column = column[1]
        #dates = ["patient_id", "service_date"]
        df = pd.read_csv(file_path)

        # 4️⃣ NULL check (column-wise)
        null_result = check_null_zero(df)
        schema = schema_detect(df)
        count_record_ret = count_record(df, 500)

        datefFormate = date_format_invalid(df,date_column)

        datefFormate = datefFormate[column]
        print(datefFormate)
        invalidDateRecords = datefFormate.to_dict(orient="records")
        columns = datefFormate.columns.tolist()
        print(date_column)

        duplicate_data2 = duplicate(df,key_col =group_col)
        print(duplicate_data2)
        duplicate_data = duplicate_data2.to_dict(orient="records")
        dulicate_columns = duplicate_data2.columns.tolist()
        print(duplicate_data)


        return render_template(
            "result.html",
            filename=file.filename,

            results=null_result,
            schema = schema,
            count_record_ret = count_record_ret,
            records = invalidDateRecords,
            columns=columns,
            duplicate_data = duplicate_data,
            dulicate_columns = dulicate_columns


        )

        null_check = check_null_zero(df)


    return render_template("upload.html")

if __name__ == "__main__":
    app.run(debug=True)
