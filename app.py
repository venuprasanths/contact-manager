from html import escape

from flask import Flask, redirect, request

app = Flask(__name__)
contacts = []


@app.route("/", methods=["GET", "POST"])
def home():
    error = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()

        if not name or not phone:
            error = "Please enter both a name and phone number."
        elif not phone.isdigit() or len(phone) != 10:
            error = "Enter a valid 10-digit phone number."
        else:
            contacts.append({"name": name, "phone": phone})
            return redirect("/")

    search = request.args.get("search", "").strip().lower()
    filtered_contacts = [
        (index, contact)
        for index, contact in enumerate(contacts)
        if not search
        or search in contact["name"].lower()
        or search in contact["phone"]
    ]

    rows = ""
    for index, contact in filtered_contacts:
        name = escape(contact["name"])
        phone = escape(contact["phone"])
        initial = escape(contact["name"][0].upper())
        rows += f"""
        <article class="contact-card">
            <div class="avatar">{initial}</div>
            <div class="contact-info">
                <h3>{name}</h3>
                <p>{phone}</p>
            </div>
            <a class="delete-button" href="/delete/{index}"
               aria-label="Delete {name}"
               onclick="return confirm('Delete this contact?')">Delete</a>
        </article>
        """

    if not rows:
        empty_message = (
            "No contacts match your search."
            if search
            else "Your contact list is empty. Add your first contact above."
        )
        rows = f'<div class="empty-state">{empty_message}</div>'

    error_message = (
        f'<div class="error-message" role="alert">{escape(error)}</div>'
        if error
        else ""
    )
    search_value = escape(request.args.get("search", "").strip())

    return f"""
    <!doctype html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Contact Manager</title>
        <style>
            :root {{
                color-scheme: light;
                font-family: Inter, "Segoe UI", Arial, sans-serif;
                color: #172033;
                background: #f4f6fb;
            }}
            * {{ box-sizing: border-box; }}
            body {{ margin: 0; min-height: 100vh; }}
            .topbar {{
                background: #fff;
                border-bottom: 1px solid #e8ebf2;
                padding: 18px 24px;
            }}
            .topbar-inner, main {{
                width: min(960px, calc(100% - 32px));
                margin: 0 auto;
            }}
            .brand {{ font-size: 18px; font-weight: 750; }}
            .brand-mark {{
                display: inline-grid;
                place-items: center;
                width: 34px;
                height: 34px;
                margin-right: 9px;
                border-radius: 11px;
                color: #fff;
                background: #5b5ce2;
                vertical-align: middle;
            }}
            main {{ padding: 42px 0 64px; }}
            .page-heading {{
                display: flex;
                align-items: end;
                justify-content: space-between;
                gap: 16px;
                margin-bottom: 25px;
            }}
            h1 {{ margin: 0 0 7px; font-size: clamp(27px, 5vw, 36px); }}
            .subtitle, .muted {{ color: #727b8d; }}
            .subtitle {{ margin: 0; }}
            .count {{
                padding: 9px 13px;
                border: 1px solid #e4e7ef;
                border-radius: 999px;
                background: #fff;
                color: #515b70;
                font-size: 14px;
                white-space: nowrap;
            }}
            .panel {{
                margin-bottom: 20px;
                padding: 24px;
                border: 1px solid #e8ebf2;
                border-radius: 16px;
                background: #fff;
                box-shadow: 0 8px 28px rgba(27, 39, 70, .04);
            }}
            .panel h2 {{ margin: 0 0 18px; font-size: 18px; }}
            .add-form {{
                display: grid;
                grid-template-columns: 1fr 1fr auto;
                gap: 12px;
            }}
            input {{
                width: 100%;
                min-width: 0;
                padding: 12px 14px;
                border: 1px solid #dce1eb;
                border-radius: 9px;
                outline: none;
                font: inherit;
            }}
            input:focus {{
                border-color: #7778ed;
                box-shadow: 0 0 0 3px rgba(91, 92, 226, .12);
            }}
            button, .delete-button {{
                display: inline-flex;
                align-items: center;
                justify-content: center;
                border: 0;
                border-radius: 9px;
                font: inherit;
                font-weight: 650;
                text-decoration: none;
                cursor: pointer;
            }}
            .primary-button {{
                padding: 12px 18px;
                color: #fff;
                background: #5b5ce2;
            }}
            .primary-button:hover {{ background: #494acb; }}
            .error-message {{
                margin-top: 14px;
                padding: 11px 13px;
                border-radius: 9px;
                color: #a12e36;
                background: #fff0f0;
            }}
            .search-form {{
                display: flex;
                gap: 10px;
            }}
            .search-form input {{ flex: 1; }}
            .secondary-button {{
                padding: 12px 17px;
                color: #4147bb;
                background: #eff0ff;
            }}
            .section-heading {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin: 30px 0 14px;
            }}
            .section-heading h2 {{ margin: 0; font-size: 20px; }}
            .contact-list {{ display: grid; gap: 10px; }}
            .contact-card {{
                display: flex;
                align-items: center;
                gap: 14px;
                padding: 15px 17px;
                border: 1px solid #e8ebf2;
                border-radius: 13px;
                background: #fff;
            }}
            .avatar {{
                display: grid;
                place-items: center;
                flex: 0 0 44px;
                width: 44px;
                height: 44px;
                border-radius: 50%;
                color: #494acb;
                background: #eff0ff;
                font-size: 18px;
                font-weight: 700;
            }}
            .contact-info {{ min-width: 0; flex: 1; }}
            .contact-info h3 {{
                overflow: hidden;
                margin: 0 0 4px;
                font-size: 16px;
                text-overflow: ellipsis;
                white-space: nowrap;
            }}
            .contact-info p {{ margin: 0; color: #727b8d; }}
            .delete-button {{
                padding: 8px 11px;
                color: #b33c47;
                background: #fff1f1;
                font-size: 14px;
            }}
            .delete-button:hover {{ background: #ffe3e4; }}
            .empty-state {{
                padding: 30px 18px;
                border: 1px dashed #d8ddea;
                border-radius: 13px;
                color: #727b8d;
                background: #fff;
                text-align: center;
            }}
            @media (max-width: 640px) {{
                main {{ padding-top: 28px; }}
                .page-heading {{ align-items: start; flex-direction: column; }}
                .panel {{ padding: 19px; }}
                .add-form {{ grid-template-columns: 1fr; }}
                .primary-button {{ width: 100%; }}
            }}
        </style>
    </head>
    <body>
        <header class="topbar">
            <div class="topbar-inner">
                <div class="brand"><span class="brand-mark">C</span>Contact Manager</div>
            </div>
        </header>
        <main>
            <div class="page-heading">
                <div>
                    <h1>Your contacts</h1>
                    <p class="subtitle">Keep the people who matter close.</p>
                </div>
                <div class="count">{len(contacts)} contact{"s" if len(contacts) != 1 else ""}</div>
            </div>

            <section class="panel">
                <h2>Add a contact</h2>
                <form class="add-form" method="post">
                    <input name="name" placeholder="Full name" aria-label="Full name" required>
                    <input name="phone" placeholder="10-digit phone number"
                           aria-label="10-digit phone number" inputmode="numeric"
                           pattern="[0-9]{{10}}" maxlength="10" required>
                    <button class="primary-button" type="submit">Add contact</button>
                </form>
                {error_message}
            </section>

            <section class="panel">
                <h2>Find a contact</h2>
                <form class="search-form" method="get">
                    <input name="search" value="{search_value}"
                           placeholder="Search by name or phone"
                           aria-label="Search by name or phone">
                    <button class="secondary-button" type="submit">Search</button>
                </form>
            </section>

            <div class="section-heading">
                <h2>Contact list</h2>
                <span class="muted">{len(filtered_contacts)} shown</span>
            </div>
            <div class="contact-list">{rows}</div>
        </main>
    </body>
    </html>
    """


@app.route("/delete/<int:index>")
def delete_contact(index):
    if 0 <= index < len(contacts):
        contacts.pop(index)
    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
