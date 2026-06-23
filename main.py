# Class: CIST 2747 Python Programming II
# Term: Spring 2026
# Instructor: Chris Bishop
# Description: Solution to Data Visualization
# Author: Aaron Lau
#
# By turning in this code, I Pledge:
# 1. That I have completed the programming assignment independently.
# 2. I have not copied the code from a student or any source.
# 3. I have not given my code to any student.
from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

app = Flask(__name__)

#CSV file
df = pd.read_csv("superbowl.csv")

team_list = sorted(df['Winner'].unique())

win_counts = df['Winner'].value_counts()

@app.route('/')
def index():
    return render_template("index.html")

@app.route("/teams", methods=['GET', 'POST'])
def teams_page():
    selected_team = None
    team_data = None

    if request.method == 'POST':
        selected_team = request.form.get("team")

        filtered_df = df[df['Winner'] == selected_team]
        team_data = filtered_df.to_dict(orient='records')

    return render_template("teams.html",
                           teams=team_list,
                           selected_team=selected_team,
                           team_data=team_data)

@app.route("/scores", methods=["GET", "POST"])
def scores_page():
    fig = None

    if request.method == "POST":
        year = int(request.form.get("year"))

        year_df = df[df["Year"] == year]

        chart = px.bar(
            x=[year_df.iloc[0]["Winner"], year_df.iloc[0]["Loser"]],
            y=[year_df.iloc[0]["WinnerPts"], year_df.iloc[0]["LoserPts"]],
            title=f"Super Bowl Scores for {year}",
            labels={"x": "Team", "y": "Points"}
        )

        fig = chart.to_html(full_html=False)

    return render_template("scores.html", fig=fig)

@app.route("/analysis")
def analysis():
    graph = px.bar(
        x=win_counts.index,
        y=win_counts.values,
        title="Super Bowl Wins by Team",
        labels={"x": "Team", "y": "Wins"}
    )

    graph_html = graph.to_html(full_html=False)

    return render_template("analysis.html", graph_html=graph_html)

if __name__ == '__main__':
    app.run(debug=True)