from flask import Flask, render_template_string, request
import pandas as pd
import os
import glob
from datetime import datetime

app = Flask(__name__)

attendance_file = "attendance.csv"
def count_registered_faces():
    image_files = glob.glob("images/*.jpg")
    image_files += glob.glob("images/*.jpeg")
    image_files += glob.glob("images/*.png")
    return len(image_files)


def count_unknown_faces():
    image_files = glob.glob("unknown_faces/*.jpg")
    return len(image_files)


def today_attendance(df):

    if len(df) == 0:
        return 0

    today = datetime.now().strftime("%d-%m-%Y")

    return len(df[df["Date"] == today])

@app.route("/")
def home():
    
    if os.path.exists(attendance_file):
        df = pd.read_csv(attendance_file)
    else:
        df = pd.DataFrame(columns=["Name", "Date", "Time"])
    search = request.args.get("search", "")

    if search: 
     df = df[df["Name"].str.contains(search, case=False, na=False)] 
    attendance_by_date = df.groupby("Date").size()
     
    chart_labels = attendance_by_date.index.tolist()
     
    chart_values = attendance_by_date.values.tolist()
    # Most Frequent Attendees
    person_attendance = df.groupby("Name").size()

    person_labels = person_attendance.index.tolist()

    person_values = person_attendance.values.tolist()

    # Weekly Attendance
    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")

    weekly = df.groupby(df["Date"].dt.isocalendar().week).size()

    week_labels = ["Week " + str(x) for x in weekly.index.tolist()]

    week_values = weekly.values.tolist()

    # Monthly Attendance
    monthly = df.groupby(df["Date"].dt.month_name()).size()

    month_labels = monthly.index.tolist()

    month_values = monthly.values.tolist()

        

    total_attendance = len(df)
    today_total = today_attendance(df)
    registered = count_registered_faces()
    unknown = count_unknown_faces()
     # Pie Chart Data
    known_count = registered
    unknown_count = unknown
    
    pie_labels = ["Known Faces", "Unknown Faces"]
    pie_values = [known_count, unknown_count]

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Face Recognition Dashboard</title>

        <style>

        body{
            background:#f4f6f9;
            font-family:Arial;
            padding:40px;
        }

        h1{
            color:#1f4e79;
        }

        .card{

            background:white;
            padding:20px;
            border-radius:10px;
            width:250px;
            box-shadow:0px 0px 10px gray;
            margin-bottom:30px;
        }

        table{

            width:100%;
            border-collapse:collapse;
            background:white;
        }

        th{

            background:#1f4e79;
            color:white;
            padding:12px;
        }

        td{

            padding:10px;
            text-align:center;
            border-bottom:1px solid #ddd;
        }

        tr:hover{

            background:#f2f2f2;

        }

        </style>
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

    </head>

    <body>

    <h1>🎓 Face Recognition Attendance Dashboard</h1>

    <div style="display:flex;gap:20px;flex-wrap:wrap;">

    <div class="card">
    <h3>Total Attendance</h3>
    <h1>{{total}}</h1>
    </div>

    <div class="card">
    <h3>Today's Attendance</h3>
    <h1>{{today}}</h1>
    </div>

    <div class="card">
    <h3>Registered Faces</h3>
    <h1>{{registered}}</h1>
    </div>

    <div class="card">
    <h3>Unknown Faces</h3>
    <h1>{{unknown}}</h1>
    </div>   
    </div>

    <!-- Search Box -->
    <form method="GET">

        <input
            type="text"
            name="search"
            placeholder="Search by Name"
            value="{{search}}"
            style="padding:10px;width:250px;">

        <button type="submit">Search</button>

    </form>

    <br>
    <h2>Attendance Per Day</h2>

    <canvas id="attendanceChart"></canvas>

   

    <br><br>

    <h2 style="color:#1f4e79;">👥 Most Frequent Attendees</h2>

    <canvas id="personChart"></canvas>

    <br><br>
    <h2 style="color:#1f4e79;">📅 Weekly Attendance Trend</h2>

    <canvas id="weekChart"></canvas>

    <br><br>
    <h2 style="color:#1f4e79;">📆 Monthly Attendance Trend</h2>

    <canvas id="monthChart"></canvas>

    <br><br>
    <h2 style="color:#1f4e79;">🥧 Known vs Unknown Faces</h2>

    <canvas id="pieChart" width="10" height="5"></canvas>

    <br><br>





    {{table|safe}}
   <script>

const ctx = document.getElementById("attendanceChart");

new Chart(ctx, {

    type: "bar",

    data: {

        labels: {{labels|safe}},

        datasets: [{

            label: "Attendance",

            data: {{values|safe}},

            backgroundColor: "#1f4e79",

            borderColor: "#154360",

            borderWidth: 2

        }]

    },

    options: {

        responsive: true,

        scales: {

            y: {

                beginAtZero: true

            }

        }

    }

});

</script> 
<script>

const ctx2 = document.getElementById('personChart');

new Chart(ctx2, {

    type: 'bar',

    data: {

        labels: {{person_labels|safe}},

        datasets: [{

            label: 'Attendance Count',

            data: {{person_values|safe}},

            backgroundColor: '#2ecc71',

            borderWidth: 2

        }]
    },

    options: {

        responsive: true,

        scales: {

            y: {

                beginAtZero: true,

                ticks: {

                    stepSize: 1

                }

            }

        }

    }

});

</script>
<script>

const week = document.getElementById("weekChart");

new Chart(week,{

    type:"line",

    data:{

        labels: {{week_labels|safe}},

        datasets:[{

            label:"Weekly Attendance",

            data: {{week_values|safe}},

            borderColor:"#e67e22",

            fill:false,

            tension:0.3

        }]

    },

    options:{

        responsive:true,

        scales:{

            y:{
                beginAtZero:true
            }

        }

    }

});

</script>
<script>

const month = document.getElementById("monthChart");

new Chart(month,{

    type:"line",

    data:{

        labels: {{month_labels|safe}},

        datasets:[{

            label:"Monthly Attendance",

            data: {{month_values|safe}},

            borderColor:"#3498db",

            fill:false,

            tension:0.4

        }]

    },

    options:{

        responsive:true,

        scales:{

            y:{
                beginAtZero:true
            }

        }

    }

});

</script>
<script>

const pie = document.getElementById("pieChart");

new Chart(pie,{

    type:"pie",

    data:{

        labels: {{pie_labels|safe}},

        datasets:[{

            data: {{pie_values|safe}},

            backgroundColor:[
                "#2ecc71",
                "#e74c3c"
            ]

        }]

    },

    options:{
        responsive:true
    }

});

</script>

</body>
    </html>

    """

    return render_template_string(
    html,
    total=total_attendance,
    today=today_total,
    registered=registered,
    unknown=unknown,
    search=search,

    labels=chart_labels,
    values=chart_values,

    person_labels=person_labels,
    person_values=person_values,
    week_labels=week_labels,
    week_values=week_values,
    month_labels=month_labels,
    month_values=month_values,
    pie_labels=pie_labels,
    pie_values=pie_values,

    table=df.to_html(index=False, classes="table")
)

if __name__ == "__main__":
    app.run(debug=True)