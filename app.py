from flask import Flask, request, jsonify, render_template, redirect, url_for, session
from structures.array_ds import ArrayDS
from structures.linked_list_ds import LinkedListDS
from structures.doublylinkedlist_ds import DoublyLinkedListDS
from structures.stack_ds import StackDS
from structures.queue_ds import QueueDS



app = Flask(__name__)
app.secret_key = "mysecretkey"  # Required for session

# Initialize data structures
array_ds = ArrayDS()
linkedlist_ds = LinkedListDS()
doublylinkedlist_ds = DoublyLinkedListDS()
stack_ds = StackDS()
queue = QueueDS()
# stack_ds, queue_ds, linkedlist_ds can be initialized similarly

# -------------------------------
# LOGIN PAGE
# -------------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        # Simple login check (hardcoded for demo)
        if username == "admin" and password == "admin":
            session["user"] = username
            return redirect(url_for("select_ds"))
        else:
            return render_template("login.html", error="Invalid username or password")
    return render_template("login.html")

# -------------------------------
# SELECT DATA STRUCTURE
# -------------------------------
@app.route("/select_ds", methods=["GET", "POST"])
def select_ds():
    if "user" not in session:
        return redirect(url_for("login"))
    
    if request.method == "POST":
        ds = request.form.get("ds")

        if ds == "array":
            return redirect(url_for("array_page"))
            
        elif ds == "linkedlist":
            # go to linked list selection page
            return redirect(url_for("select_linkedlist"))
       
        elif ds == "stack":
            return redirect(url_for("stack_page"))
       
        elif ds == "queue":
            return redirect(url_for("queue_page"))

    return render_template("select_ds.html")
# -------------------------------
# ARRAY PAGE
# -------------------------------
@app.route("/array")
def array_page():
    if "user" not in session:
        return redirect(url_for("login"))
     # Clear the array for fresh start
    array_ds.arr = []  # reset backend array
    session.pop("array", None)  # remove session storage if used

    return render_template("array.html")  # your current array index.html

# -------------------------------
# ARRAY API (CRUD)
# -------------------------------

@app.route("/array/sort", methods=["POST"])
def array_sort():
    order = request.json.get("order", "asc")
    arr, time_taken = array_ds.sort_array(order)

    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(n log n)",
        "space_complexity": "O(n)"
    })



@app.route("/array/insert", methods=["POST"])
def array_insert():
    value = request.json["value"]
    arr, time_taken = array_ds.insert(value)
    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(1)",
        "space_complexity": "O(1)"
    })

@app.route("/array/update", methods=["POST"])
def array_update():
    index = int(request.json["index"])
    value = request.json["value"]
    arr, time_taken = array_ds.update(index, value)
    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(1)",
        "space_complexity": "O(1)"
    })
@app.route("/array/delete", methods=["POST"])
def array_delete():
    index = int(request.json["index"])
    arr, time_taken = array_ds.delete(index)
    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(n)",
        "space_complexity": "O(1)"
    })



@app.route("/array", methods=["GET"])
def get_array():
    return jsonify({"array": array_ds.arr})

#------------linkedlist ---------------------
@app.route("/select_linkedlist")
def select_linkedlist():
    return render_template("select_linkedlist.html")

@app.route("/doublylinkedlist")
def doublylinkedlist_page():
    global doublylinkedlist_ds
    doublylinkedlist_ds=DoublyLinkedListDS()
    return render_template("doublylinkedlist.html")


@app.route("/linkedlist")
def linkedlist_page():
    if "user" not in session:
        return redirect(url_for("login"))
    global linkedlist_ds
    linkedlist_ds = LinkedListDS()
    return render_template("linkedlist.html")


@app.route("/linkedlist/insert", methods=["POST"])
def linkedlist_insert():
    value = request.json["value"]
    arr, time_taken = linkedlist_ds.insert(value)
    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(n)"
    })


@app.route("/linkedlist/update", methods=["POST"])
def linkedlist_update():
    index = int(request.json["index"])
    value = request.json["value"]
    arr, time_taken = linkedlist_ds.update(index, value)
    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(n)"
    })


@app.route("/linkedlist/delete", methods=["POST"])
def linkedlist_delete():
    index = int(request.json["index"])
    arr, time_taken = linkedlist_ds.delete(index)
    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(n)"
    })


@app.route("/linkedlist", methods=["GET"])
def get_linkedlist():
    return jsonify({
        "array": linkedlist_ds.to_list()
    })

#--------double linked list------------------
@app.route("/doublylinkedlist/insert", methods=["POST"])
def dll_insert():
    value = request.json["value"]
    arr, t = doublylinkedlist_ds.insert(value)
    return jsonify({"array": arr, "time": t, "complexity":"O(n)"})


@app.route("/doublylinkedlist/update", methods=["POST"])
def dll_update():
    index = int(request.json["index"])
    value = request.json["value"]
    arr, t = doublylinkedlist_ds.update(index, value)
    return jsonify({"array": arr, "time": t, "complexity":"O(n)"})


@app.route("/doublylinkedlist/delete", methods=["POST"])
def dll_delete():
    index = int(request.json["index"])
    arr, t = doublylinkedlist_ds.delete(index)
    return jsonify({"array": arr, "time": t, "complexity":"O(n)"})


@app.route("/doublylinkedlist/data")
def dll_data():
    return jsonify({
        "array": doublylinkedlist_ds.to_list()
    })

@app.route("/doublylinkedlist/forward")
def dll_forward():
    return jsonify({
        "array": doublylinkedlist_ds.to_list()
    })


@app.route("/doublylinkedlist/backward")
def dll_backward():
    return jsonify({
        "array": doublylinkedlist_ds.to_list_backward()
    })
#------------stack code start---------------------
@app.route("/stack")
def stack_page():
    if "user" not in session:
        return redirect(url_for("login"))

    global stack_ds
    stack_ds = StackDS()   # fresh stack
    return render_template("stack.html")

@app.route("/stack/push", methods=["POST"])
def stack_push():
    value = request.json["value"]
    arr, time_taken = stack_ds.push(value)

    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(1)",
        "space_complexity": "O(1)"
    })

@app.route("/stack/pop", methods=["POST"])
def stack_pop():
    value, time_taken, success = stack_ds.pop()

    return jsonify({
        "popped": value,
        "success": success,
        "array": stack_ds.to_list(),
        "time": time_taken,
        "complexity": "O(1)",
        "space_complexity": "O(1)"
    })

@app.route("/stack", methods=["GET"])
def get_stack():
    return jsonify({
        "array": stack_ds.to_list()
    })

#--------queue start-----------------------------------

@app.route("/queue")
def queue_page():
    if "user" not in session:
        return redirect(url_for("login"))

    global queue_ds
    queue_ds = QueueDS()   # fresh queue
    return render_template("queue.html")


@app.route("/queue/enqueue", methods=["POST"])
def queue_enqueue():
    value = request.json["value"]

    arr, time_taken = queue_ds.enqueue(value)

    return jsonify({
        "array": arr,
        "time": time_taken,
        "complexity": "O(1)",
        "space_complexity": "O(1)"
    })


@app.route("/queue/dequeue", methods=["POST"])
def queue_dequeue():
    value, time_taken, success = queue_ds.dequeue()

    return jsonify({
        "dequeued": value,
        "success": success,
        "array": queue_ds.to_list(),
        "time": time_taken,
        "complexity": "O(n)",
        "space_complexity": "O(1)"
    })


@app.route("/queue", methods=["GET"])
def get_queue():
    return jsonify({
        "array": queue_ds.to_list()
    })

#-------Thank you page----------------
@app.route("/thank-you")
def thank_you():
    return render_template("thank_you.html")


# -------------------------------
# LOGOUT
# -------------------------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
