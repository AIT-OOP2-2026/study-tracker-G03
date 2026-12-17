document.addEventListener("DOMContentLoaded", () => {
  const canvas = document.getElementById("subject-study-chart");
  const dataElement = document.getElementById("subject-chart-data");

  if (!canvas || !dataElement || typeof Chart === "undefined") {
    return;
  }

  let subjectChartData;
  try {
    subjectChartData = JSON.parse(dataElement.textContent);
  } catch (error) {
    console.error("subjectChartData の読み込みに失敗しました:", error);
    return;
  }

  const labels = Array.isArray(subjectChartData.labels) ? subjectChartData.labels : [];
  const minutes = Array.isArray(subjectChartData.minutes) ? subjectChartData.minutes : [];

  new Chart(canvas, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "学習時間（分）",
          data: minutes,
          borderWidth: 1,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        x: {
          title: {
            display: true,
            text: "科目名",
          },
        },
        y: {
          beginAtZero: true,
          title: {
            display: true,
            text: "学習時間（分）",
          },
          ticks: {
            precision: 0,
          },
        },
      },
    },
  });
});