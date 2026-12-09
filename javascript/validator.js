function toggleVisibility() {
            const pwdInput = document.getElementById("password");
            const toggleBtn = document.getElementById("toggleBtn");
            const mostrar = pwdInput.type === "password";

            pwdInput.type = mostrar ? "text" : "password";
            toggleBtn.textContent = mostrar ? "🙈" : "👁️";
            toggleBtn.setAttribute("aria-label", mostrar ? "Ocultar senha" : "Mostrar senha");
        }

        function validatePassword() {
            const pwd = document.getElementById("password").value;
            const rules = {
                length: pwd.length >= 8,
                uppercase: /[A-Z]/.test(pwd),
                lowercase: /[a-z]/.test(pwd),
                number: /[0-9]/.test(pwd),
                special: /[@$!%*?&]/.test(pwd)
            };

            Object.entries(rules).forEach(([id, valid]) => {
                document.getElementById(id).classList.toggle("valid", valid);
            });

            const score = Object.values(rules).filter(Boolean).length;
            const strengthBar = document.getElementById("strengthBar");
            const colors = ["#e74c3c", "#e67e22", "#f1c40f", "#3498db", "#2ecc71"];

            strengthBar.style.width = pwd.length === 0 ? "0%" : String(score * 20) + "%";
            if (pwd.length > 0) {
                strengthBar.style.backgroundColor = colors[Math.max(score - 1, 0)];
            }
        }
