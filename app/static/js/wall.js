const latestList = document.getElementById("latestList");
const hotList = document.getElementById("hotList");
const subjectFilter = document.getElementById("subjectFilter");
const prayerTpl = document.getElementById("prayerTpl");

function formatTime(isoTime) {
    const date = new Date(isoTime);
    return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")} ${String(date.getHours()).padStart(2, "0")}:${String(date.getMinutes()).padStart(2, "0")}`;
}

function buildCard(item) {
    const node = prayerTpl.content.firstElementChild.cloneNode(true);
    node.querySelector(".subject").textContent = item.subjectName;
    node.querySelector(".time").textContent = formatTime(item.createdAt);
    node.querySelector(".content").textContent = item.content;
    node.querySelector(".nickname").textContent = `by ${item.nickname}`;

    const likeBtn = node.querySelector(".like-btn");
    const count = node.querySelector(".count");
    count.textContent = item.likeCount;

    likeBtn.addEventListener("click", async () => {
        likeBtn.disabled = true;
        try {
            const res = await fetch(`/api/prayers/${item.id}/like`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
            });

            const data = await res.json().catch(() => ({}));
            if (!res.ok) {
                alert(data.error || "点赞失败，请稍后再试。");
                likeBtn.disabled = false;
                return;
            }

            count.textContent = data.likeCount;
        } catch (err) {
            alert("网络错误，点赞失败。");
            likeBtn.disabled = false;
        }
    });

    return node;
}

function renderList(container, items) {
    container.innerHTML = "";
    if (!items.length) {
        container.innerHTML = "<p>暂时还没有祈愿，快来发布第一条。</p>";
        return;
    }

    items.forEach((item) => {
        container.appendChild(buildCard(item));
    });
}

async function loadPrayers() {
    const subject = subjectFilter.value;
    const query = new URLSearchParams({ page_size: "20" });

    if (subject) {
        query.set("subject", subject);
    }

    const [latestRes, hotRes] = await Promise.all([
        fetch(`/api/prayers?sort=latest&${query.toString()}`),
        fetch(`/api/prayers?sort=hot&${query.toString()}`),
    ]);

    const latestData = await latestRes.json().catch(() => ({}));
    const hotData = await hotRes.json().catch(() => ({}));

    renderList(latestList, latestData.items || []);
    renderList(hotList, hotData.items || []);
}

function initFilterFromQuery() {
    const params = new URLSearchParams(window.location.search);
    const subject = params.get("subject");
    if (subject) {
        subjectFilter.value = subject;
    }
}

subjectFilter.addEventListener("change", () => {
    loadPrayers();
});

initFilterFromQuery();
loadPrayers();
