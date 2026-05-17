from flask import Flask,render_template,request,redirect
app=Flask(__name__)
applications=[]
@app.route("/",methods=["GET","POST"])
def home():
    if request.method =="POST":
        company=request.form["company"]
        role=request.form["role"]
        status=request.form["status"]
        applications.append({
            "company":company,
            "role":role,
            "status":status
        })
    return render_template("index.html",applications=applications)
@app.route("/delete/<int:index>")
def delete_application(index):
      if 0 <= index < len(applications):
        applications.pop(index)

        return redirect("/")
if __name__ == "__main__":
    app.run(debug=True)