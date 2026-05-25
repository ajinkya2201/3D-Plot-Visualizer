from flask import Flask,render_template,request
import os
import pandas as pd
import plotly.express as px

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/upload',methods=["POST"])
def upload_file():
    file = request.files['file']

    if file:
        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            file.filename
        )

        file.save(filepath)

        df  = pd.read_csv(filepath)
        columns = df.columns.tolist()


        return render_template('index.html',
                        columns = columns,
                        filename = file.filename)
    
    return "No File Uploaded"


@app.route('/plot',methods=['POST'])
def generate_plot():
    filename = request.form['filename']
    

    x_axis = request.form['x_axis']
    y_axis = request.form['y_axis']
    z_axis = request.form['z_axis']

    plot_type = request.form['plot_type']

    graph_title = request.form['graph_title']
    marker_size = request.form['marker_size']
    color_column = request.form['color_column']

    filepath = os.path.join(app.config['UPLOAD_FOLDER'],
        filename)
    

    df = pd.read_csv(filepath)

    if plot_type == 'scatter':
        fig = px.scatter_3d(df,
                x = x_axis,
                y = y_axis,
                z = z_axis,
                color=color_column,
                title=graph_title)
        
    elif plot_type == 'line':
        fig = px.line_3d(df,
                x = x_axis,
                y = y_axis,
                z = z_axis,
                color=color_column,
                title=graph_title)
        
    elif plot_type == 'surface':
         fig = px.scatter_3d(df,
                x = x_axis,
                y = y_axis,
                z = z_axis)
    

    fig.update_traces(
    marker=dict(
        size=int(marker_size)
    )
)
    
    
    graph_html = fig.to_html(full_html = False)

    return render_template('index.html',
                           graph_html=graph_html,
                           columns = df.columns.tolist(),
                           filename = filename)


if __name__ == '__main__':
    app.run(debug=True)