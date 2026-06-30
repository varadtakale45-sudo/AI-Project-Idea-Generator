$("#generateBtn").click(function () {

    let data = {
        language: $("#language").val(),
        skill: $("#skill").val(),
        interest: $("#interest").val(),
        goal: $("#goal").val()
    };

    $.ajax({

        url: "/recommend",

        type: "POST",

        contentType: "application/json",

        data: JSON.stringify(data),

        success: function (projects) {

            $("#results").html("");

            for (let i = 0; i < projects.length; i++) {

                let project = projects[i];

                let roadmap = "";

                for (let j = 0; j < project.roadmap.length; j++) {

                    roadmap += "<li>" + project.roadmap[j] + "</li>";

                }

                $("#results").append(`

                <div class="card shadow mt-4">

                    <div class="card-body">

                        <h3 class="text-primary">
                            ${project.title}
                        </h3>

                        <span class="badge bg-success">
                            ${project.difficulty}
                        </span>

                        <span class="badge bg-info text-dark ms-2">
                            ${project.time}
                        </span>

                        <hr>

                        <p>
                            <strong>Libraries:</strong><br>
                            ${project.libraries}
                        </p>

                        <p>
                            <strong>Description:</strong><br>
                            ${project.description}
                        </p>

                        <p>
                            <strong>Resume Score:</strong>
                            ${project.resume_score}/10
                        </p>

                        <p>
                            <strong>Rating:</strong>
                            ${project.rating}
                        </p>

                        <h5 class="mt-3">
                            Learning Roadmap
                        </h5>

                        <ul>

                            ${roadmap}

                        </ul>

                    </div>

                </div>

                `);

            }

        },

        error: function () {

            alert("Server Error!");

        }

    });

});