function togglePwd(id, btn) {

    const input = document.getElementById(id);

    if (input.type === "password") {

        input.type = "text";

        btn.textContent = "🙈";

    }

    else {

        input.type = "password";

        btn.textContent = "👁";

    }
}