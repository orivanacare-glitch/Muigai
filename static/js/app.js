
/* =====================================================
   MUIGAI EXPERIENCE
   Main interactive controller
===================================================== */

document.addEventListener("DOMContentLoaded", async () => {

    // --------------------------------------------------
    // ELEMENTS
    // --------------------------------------------------

    const landingPage = document.getElementById("landingPage");
    const poemPage = document.getElementById("poemPage");
    const finalPage = document.getElementById("finalPage");

    const beginButton = document.getElementById("beginButton");
    const homeButton = document.getElementById("homeButton");

    const continueButton = document.getElementById("continueButton");
    const previousButton = document.getElementById("previousButton");

    const replayButton = document.getElementById("replayButton");

    const poemNumber = document.getElementById("poemNumber");
    const poemTitle = document.getElementById("poemTitle");
    const poemSubtitle = document.getElementById("poemSubtitle");
    const poemIntro = document.getElementById("poemIntro");

    const poemContent = document.getElementById("poemContent");

    const progressBar = document.getElementById("progressBar");
    const progressLabel = document.getElementById("progressLabel");

    const passageCounter = document.getElementById("passageCounter");
    const continueText = document.getElementById("continueText");


    // --------------------------------------------------
    // APPLICATION STATE
    // --------------------------------------------------

    let poems = [];

    let currentPoem = 0;
    let currentPassage = 0;

    const pageBreaks = {
        1: [3, 6, 9, 12, 15, 18],
        2: [3, 6, 9, 12, 15, 18],
        3: [3, 6, 9, 12, 15, 18]
    };

    let isTransitioning = false;

    const stateKey = "muigai-experience-state";


    function saveState() {

        let screen = "landing";

        if (poemPage.classList.contains("active")) {
            screen = "poem";
        } else if (finalPage.classList.contains("active")) {
            screen = "final";
        }

        try {

            localStorage.setItem(stateKey, JSON.stringify({
                screen,
                poem: currentPoem,
                passage: currentPassage
            }));

        } catch (error) {

            console.warn("Could not save reading progress.", error);

        }

    }


    function restoreState() {

        if (!poems.length) return;

        let saved;

        try {

            saved = JSON.parse(localStorage.getItem(stateKey));

        } catch (error) {

            console.warn("Could not restore reading progress.", error);
            return;

        }

        if (!saved || typeof saved !== "object") return;

        const poemCount = poems.length;

        currentPoem = Number.isInteger(saved.poem)
            ? Math.min(Math.max(saved.poem, 0), poemCount - 1)
            : 0;

        const passageCount = poems[currentPoem].pages.length;

        currentPassage = Number.isInteger(saved.passage)
            ? Math.min(Math.max(saved.passage, 0), passageCount - 1)
            : 0;

        if (saved.screen === "final") {

            showScreen(finalPage);
            document.body.dataset.theme = "final";

        } else if (saved.screen === "poem") {

            showScreen(poemPage);
            renderPoem();

        }

        saveState();

    }


    // --------------------------------------------------
    // LOAD POEMS FROM FLASK BACKEND
    // --------------------------------------------------

    async function loadPoems() {

        try {

            const response = await fetch("/api/poems");

            if (!response.ok) {
                throw new Error("Could not load poems.");
            }

            poems = await response.json();

            if (!poems.length) {
                throw new Error("No poems available.");
            }

            poems.forEach(poem => {
                const breaks = pageBreaks[poem.id] || [];
                const pages = [];
                let start = 0;

                [...breaks, poem.sections.length].forEach(end => {
                    pages.push(poem.sections.slice(start, end));
                    start = end;
                });

                poem.pages = pages;
            });

        } catch (error) {

            console.error(error);

            alert(
                "Something went wrong loading the poems. " +
                "Please refresh the page."
            );

        }

    }


    // --------------------------------------------------
    // SCREEN MANAGEMENT
    // --------------------------------------------------

    function showScreen(screen) {

        [landingPage, poemPage, finalPage].forEach(page => {
            page.classList.remove("active");
        });

        screen.classList.add("active");

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

        saveState();

    }


    // --------------------------------------------------
    // START EXPERIENCE
    // --------------------------------------------------

    beginButton.addEventListener("click", async () => {

        if (!poems.length) {

            await loadPoems();

        }

        if (!poems.length) return;

        currentPoem = 0;
        currentPassage = 0;

        showScreen(poemPage);

        renderPoem();

        saveState();

    });


    // --------------------------------------------------
    // RENDER POEM
    // --------------------------------------------------

    function renderPoem() {

        const poem = poems[currentPoem];

        const totalPassages = poem.pages.length;

        // Unique atmosphere for each poem

        document.body.dataset.theme = poem.theme;

        document.body.dataset.poem = String(poem.id);

        poemNumber.textContent = poem.number;

        poemTitle.textContent = poem.title;

        poemSubtitle.textContent = poem.subtitle;

        poemIntro.textContent = poem.intro;


        // Update passage content

        const pageSections = poem.pages[currentPassage];

        poemContent.classList.add("fade-out");

        setTimeout(() => {

            poemContent.innerHTML = "";

            pageSections.forEach(lines => {

                const paragraph = document.createElement("div");
                paragraph.classList.add("poem-paragraph");

                lines.forEach(line => {

                    const lineElement = document.createElement("p");

                    if (line === "") {

                        lineElement.classList.add("empty-line");

                        lineElement.innerHTML = "&nbsp;";

                    } else {

                        lineElement.textContent = line;

                        // Highlight selected emotional passages

                        if (
                            line.startsWith("You became") ||
                            line.startsWith("But listen") ||
                            line.startsWith("I don't want") ||
                            line.startsWith("Let me") ||
                            line.startsWith("And Muigai")
                        ) {

                            lineElement.classList.add("emphasis");

                        }

                    }

                    paragraph.appendChild(lineElement);

                });

                poemContent.appendChild(paragraph);

            });

            const panels = poemContent.querySelectorAll(".poem-paragraph");

            if (panels.length >= 2) {

                panels[0].classList.add("passage-left");

                panels[1].classList.add("passage-right");

                if (panels[2]) {

                    while (panels[2].firstChild) {

                        panels[1].appendChild(panels[2].firstChild);

                    }

                    panels[2].remove();

                }

                const separator = document.createElement("div");
                separator.classList.add("passage-separator");
                separator.setAttribute("aria-hidden", "true");
                separator.innerHTML = "<span></span><i>✦</i><span></span>";

                poemContent.insertBefore(separator, panels[1]);

            }


            poemContent.classList.remove("fade-out");
            poemContent.classList.add("fade-in");


            // Passage counter

            passageCounter.textContent =
                `PASSAGE ${currentPassage + 1} OF ${totalPassages}`;


            // Continue button text

            if (currentPassage === totalPassages - 1) {

                if (currentPoem === poems.length - 1) {

                    continueText.textContent = "One last thing...";

                } else {

                    continueText.textContent = "Continue to the next poem";

                }

            } else {

                continueText.textContent = "Continue reading";

            }


            // Previous button

            previousButton.style.visibility =
                currentPassage === 0 && currentPoem === 0
                    ? "hidden"
                    : "visible";


            updateProgress();

            poemContent.classList.remove("fade-in");

        }, 350);

    }


    // --------------------------------------------------
    // PROGRESS TRACKING
    // --------------------------------------------------

    function updateProgress() {

        const totalPassages = poems.reduce(
            (total, poem) => total + poem.pages.length,
            0
        );

        let completedPassages = 0;

        for (let i = 0; i < currentPoem; i++) {

            completedPassages += poems[i].pages.length;

        }

        completedPassages += currentPassage + 1;

        const percentage =
            (completedPassages / totalPassages) * 100;

        progressBar.style.width = percentage + "%";

        progressLabel.textContent =
            `${String(currentPoem + 1).padStart(2, "0")} / 03`;

    }


    // --------------------------------------------------
    // CONTINUE READING
    // --------------------------------------------------

    continueButton.addEventListener("click", () => {

        if (isTransitioning) return;

        const poem = poems[currentPoem];

        if (currentPassage < poem.pages.length - 1) {

            currentPassage++;

            renderPoem();

            saveState();

            window.scrollTo({
                top: 0,
                behavior: "smooth"
            });

        } else {

            // Last passage of current poem

            if (currentPoem < poems.length - 1) {

                isTransitioning = true;

                poemContent.classList.add("fade-out");

                setTimeout(() => {

                    currentPoem++;

                    currentPassage = 0;

                    renderPoem();

                    saveState();

                    window.scrollTo({
                        top: 0,
                        behavior: "smooth"
                    });

                    isTransitioning = false;

                }, 500);

            } else {

                // All three poems completed

                showScreen(finalPage);

                document.body.dataset.theme = "final";

            }

        }

    });


    // --------------------------------------------------
    // PREVIOUS PASSAGE
    // --------------------------------------------------

    previousButton.addEventListener("click", () => {

        if (isTransitioning) return;

        if (currentPassage > 0) {

            currentPassage--;

        } else if (currentPoem > 0) {

            currentPoem--;

            currentPassage =
                poems[currentPoem].pages.length - 1;

        } else {

            return;

        }

        renderPoem();

        saveState();

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    });


    // --------------------------------------------------
    // HOME BUTTON
    // --------------------------------------------------

    homeButton.addEventListener("click", () => {

        showScreen(landingPage);

    });


    // --------------------------------------------------
    // REPLAY EXPERIENCE
    // --------------------------------------------------

    replayButton.addEventListener("click", () => {

        currentPoem = 0;

        currentPassage = 0;

        showScreen(poemPage);

        renderPoem();

        saveState();

    });


    // --------------------------------------------------
    // FLOATING PARTICLES
    // --------------------------------------------------

    function createParticles() {

        const container = document.getElementById("particles");

        const symbols = ["✧", "·", "♡", "✦"];

        for (let i = 0; i < 22; i++) {

            const particle = document.createElement("span");

            particle.className = "particle";

            particle.textContent =
                symbols[Math.floor(Math.random() * symbols.length)];

            particle.style.left = Math.random() * 100 + "%";

            particle.style.fontSize =
                (8 + Math.random() * 12) + "px";

            particle.style.animationDuration =
                (12 + Math.random() * 18) + "s";

            particle.style.animationDelay =
                (Math.random() * 15) + "s";

            container.appendChild(particle);

        }

    }


    // --------------------------------------------------
    // INITIALISE
    // --------------------------------------------------

    createParticles();

    await loadPoems();

    restoreState();

});
