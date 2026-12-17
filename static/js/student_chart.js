document.addEventListener('DOMContentLoaded', () => {
    const canvas = document.getElementById('student-study-chart');
    if (!canvas || !studentChartData || studentChartData.record_count === 0) {
        return;
    }

    new Chart(canvas, {
        type: 'bar',
        data: {
            labels: studentChartData.labels,
            datasets: [{
                label: '学習時間（分）',
                data: studentChartData.minutes,
                backgroundColor: [
                    'rgba(255, 99, 132, 0.2)',   // 1位
                    'rgba(255, 159, 64, 0.2)',   // 2位
                    'rgba(255, 205, 86, 0.2)',   // 3位
                ],
                borderColor: [
                    'rgb(255, 99, 132)',
                    'rgb(255, 159, 64)',
                    'rgb(255, 205, 86)',
                ],
                borderWidth: 1,
            }],
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            plugins: {
                legend: {
                    display: false,
                },
            },
            scales: {
                x: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: '学習時間（分）',
                    },
                },
            },
        },
    });
});