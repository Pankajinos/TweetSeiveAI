// Use a message box instead of alert()
function showMessage(text) {
    const msgBox = document.getElementById('message-box');
    const msgText = document.getElementById('message-text');
    msgText.textContent = text;
    msgBox.classList.remove('hidden');
    setTimeout(() => {
        msgBox.classList.add('hidden');
    }, 3000);
}

document.addEventListener('DOMContentLoaded', () => {
    let selectedCategory = null;  // store category from sidebar

    const analyzeBtn = document.getElementById('analyze-btn');
    const clustersContainer = document.getElementById('clusters-container');
    const clusteringResults = document.getElementById('clustering-results');
    const analysisResults = document.getElementById('analysis-results');
    const analysisSummary = document.getElementById('analysis-summary');
    const loadingSpinner = document.getElementById('loading-spinner');

    document.querySelectorAll("nav button[data-category]").forEach(btn => {
        btn.addEventListener("click", () => {
            // highlight selection
            document.querySelectorAll("nav button[data-category]").forEach(b => b.classList.remove("bg-indigo-200"));
            btn.classList.add("bg-indigo-200");

            selectedCategory = btn.dataset.category;  // <-- save category
            showMessage(`Selected Category: ${selectedCategory}`);
        });
    });

    analyzeBtn.addEventListener('click', async () => {
        if (!selectedCategory) {
            showMessage("Please select a category first.");
            return;
        }

        loadingSpinner.classList.remove('hidden');
        clusteringResults.classList.add('hidden');
        analysisResults.classList.add('hidden');

        try {
            const response = await fetch('http://127.0.0.1:8000/analyze', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ category: selectedCategory })  // <-- use stored category
            });

            if (!response.ok) {
                const errorData = await response.json();
                showMessage(errorData.detail || "An error occurred during clustering.");
                return;
            }

            const data = await response.json();
            displayClusters(data.clusters);
            loadingSpinner.classList.add('hidden');
            clusteringResults.classList.remove('hidden');

        } catch (error) {
            loadingSpinner.classList.add('hidden');
            showMessage("Failed to connect to the server. Please ensure the backend is running.");
            console.error(error);
        }
    });

    function displayClusters(clustersData) {
        clustersContainer.innerHTML = '';
        clustersData.forEach(cluster => {
            const clusterDiv = document.createElement('div');
            clusterDiv.className = "bg-gray-50 border border-gray-200 rounded-lg p-4 cursor-pointer hover:shadow-md transition-shadow";
            clusterDiv.setAttribute('data-tweets', JSON.stringify(cluster.tweets));

            const topHashtagsHtml = cluster.top_hashtags.map(tag => {
                const tagName = tag[0];
                const count = tag[1];
                return `<span class="bg-blue-200 text-blue-800 text-xs font-medium px-2.5 py-0.5 rounded-full">#${tagName} (${count})</span>`;
            }).join(' ');

            const sampleTweets = cluster.tweets.slice(0, 2).map(tweet => `<p class="text-sm text-gray-600 truncate">"${tweet}"</p>`).join('');

            clusterDiv.innerHTML = `
                <h3 class="text-lg font-semibold text-gray-800 mb-2">Cluster ${cluster.id + 1} (${cluster.count} tweets)</h3>
                <div class="flex flex-wrap gap-2 mb-2">${topHashtagsHtml}</div>
                <div class="space-y-1 mt-2">${sampleTweets}</div>
                <button class="analyze-cluster-btn mt-4 px-4 py-2 bg-green-600 text-white rounded-md shadow-sm hover:bg-green-700 transition-colors" data-cluster-id="${cluster.id}">Analyze This Cluster</button>
            `;
            clustersContainer.appendChild(clusterDiv);
        });

        document.querySelectorAll('.analyze-cluster-btn').forEach(button => {
            button.addEventListener('click', async (event) => {
                const parentCluster = event.target.closest('.rounded-lg');
                const tweets = JSON.parse(parentCluster.getAttribute('data-tweets'));

                try {
                    const response = await fetch('http://127.0.0.1:8000/analyze-cluster', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({ tweets: tweets })
                    });

                    if (!response.ok) {
                        const errorData = await response.json();
                        showMessage(errorData.detail || "An error occurred during analysis.");
                        return;
                    }

                    const analysisData = await response.json();
                    displayAnalysis(analysisData);
                    analysisResults.classList.remove('hidden');
                    analysisResults.scrollIntoView({ behavior: 'smooth' });
                } catch (error) {
                    showMessage("Failed to connect to the server. Please ensure the backend is running.");
                    console.error(error);
                }
            });
        });
    }

    function displayAnalysis(analysisData) {
        analysisSummary.innerHTML = `
            <p class="mb-4 text-gray-700 font-medium">Total tweets analyzed: <span class="text-blue-600 font-bold">${analysisData.total_tweets}</span></p>
            <div class="space-y-3">
                <div>
                    <p class="font-semibold text-gray-800 mb-1">Sentiment Analysis:</p>
                    <ul class="list-disc list-inside space-y-1 pl-4">
                        <li class="text-green-600">Positive: ${analysisData.sentiment.Positive}</li>
                        <li class="text-red-600">Negative: ${analysisData.sentiment.Negative}</li>
                        <li class="text-gray-500">Neutral: ${analysisData.sentiment.Neutral}</li>
                    </ul>
                </div>
                <div>
                    <p class="font-semibold text-gray-800 mb-1">Bot Risk:</p>
                    <ul class="list-disc list-inside space-y-1 pl-4">
                        <li class="text-red-600">High: ${analysisData.bot_risk.High}</li>
                        <li class="text-green-600">Low: ${analysisData.bot_risk.Low}</li>
                    </ul>
                </div>
                <div>
                    <p class="font-semibold text-gray-800 mb-1">Misinformation Risk:</p>
                    <ul class="list-disc list-inside space-y-1 pl-4">
                        <li class="text-red-600">Possible Misinformation: ${analysisData.misinformation['Possible Misinformation']}</li>
                        <li class="text-green-600">Low Risk: ${analysisData.misinformation['Low Risk']}</li>
                    </ul>
                </div>
            </div>
        `;
    }
});
