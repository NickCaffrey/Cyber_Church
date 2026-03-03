const form = document.getElementById("prayerForm");
const message = document.getElementById("formMessage");

function showMessage(text, isError = false) {
    if (!message) {
        return;
    }
    message.textContent = text;
    message.classList.toggle("error", isError);
}

if (form) {
    form.addEventListener("submit", async (event) => {
        event.preventDefault();

        const submitBtn = form.querySelector("button[type='submit']");
        submitBtn.disabled = true;

        const payload = {
            subject_slug: form.subject_slug.value,
            nickname: form.nickname.value.trim(),
            content: form.content.value.trim(),
            ack_disclaimer: form.ack_disclaimer.checked,
        };

        try {
            const res = await fetch("/api/prayers", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify(payload),
            });

            const data = await res.json().catch(() => ({}));
            if (!res.ok) {
                showMessage(data.error || "提交失败", true);
                submitBtn.disabled = false;
                return;
            }

            showMessage("已提交", false);
            form.reset();
            setTimeout(() => {
                window.location.href = `/wall?subject=${encodeURIComponent(payload.subject_slug)}`;
            }, 800);
        } catch (error) {
            showMessage("网络错误", true);
            submitBtn.disabled = false;
        }
    });
}
