# Browser attempts and supplemental judgments

## Browser retries

Each of the following tasks received an HTTP 500 response and was attempted once more in a new session. The second attempt determines the outcome. No browser trajectory or screenshot was returned for the first request in these four cases. Its recorded zero calls cannot establish how much work occurred on the server.

| Task | First response | Second attempt | Final verdict |
| --- | --- | --- | --- |
| ArXiv--9 | [Response body decoding error](run/attempts/ArXiv--9/attempt-01/http_error.body) · [Log](run/attempts/ArXiv--9/attempt-01/run.json) | [Evidence](run/attempts/ArXiv--9/attempt-02) | success |
| ArXiv--25 | [Response body decoding error](run/attempts/ArXiv--25/attempt-01/http_error.body) · [Log](run/attempts/ArXiv--25/attempt-01/run.json) | [Evidence](run/attempts/ArXiv--25/attempt-02) | success |
| Booking--36 | [Agent stopped after repeatedly requesting the same tools without progress](run/attempts/Booking--36/attempt-01/http_error.body) · [Log](run/attempts/Booking--36/attempt-01/run.json) | [Evidence](run/attempts/Booking--36/attempt-02) | success |
| ESPN--2 | [Response body decoding error](run/attempts/ESPN--2/attempt-01/http_error.body) · [Log](run/attempts/ESPN--2/attempt-01/run.json) | [Evidence](run/attempts/ESPN--2/attempt-02) | success |

The [schedule](run/schedule.jsonl) records one dispatch per task. The [execution log](run/execution.log) records the individual attempts within each dispatch. The retry for Booking--36 followed an agent stall, so the four HTTP errors do not all have the same cause.

## Judge connection failures

These are four different tasks. The initial Judge request produced an API connection error and no verdict. The supplemental request used the same model and frozen input, including the images. No browser task was repeated for this group. The two sets of request records have identical input and wire-message hashes.

| Task | First Judge request | Supplemental request | Returned verdict |
| --- | --- | --- | --- |
| Cambridge Dictionary--36 | [Request](run/tasks/Cambridge_Dictionary--36-c9cd1327/judge_request.json) · [Error](run/tasks/Cambridge_Dictionary--36-c9cd1327/judge.json) | [Request](supplemental/tasks/Cambridge_Dictionary--36-c9cd1327/judge_request.json) · [Raw response](supplemental/tasks/Cambridge_Dictionary--36-c9cd1327/judge_raw_response.json) | [success](supplemental/tasks/Cambridge_Dictionary--36-c9cd1327/judge.json) |
| Cambridge Dictionary--37 | [Request](run/tasks/Cambridge_Dictionary--37-38515393/judge_request.json) · [Error](run/tasks/Cambridge_Dictionary--37-38515393/judge.json) | [Request](supplemental/tasks/Cambridge_Dictionary--37-38515393/judge_request.json) · [Raw response](supplemental/tasks/Cambridge_Dictionary--37-38515393/judge_raw_response.json) | [success](supplemental/tasks/Cambridge_Dictionary--37-38515393/judge.json) |
| Cambridge Dictionary--38 | [Request](run/tasks/Cambridge_Dictionary--38-865c955f/judge_request.json) · [Error](run/tasks/Cambridge_Dictionary--38-865c955f/judge.json) | [Request](supplemental/tasks/Cambridge_Dictionary--38-865c955f/judge_request.json) · [Raw response](supplemental/tasks/Cambridge_Dictionary--38-865c955f/judge_raw_response.json) | [success](supplemental/tasks/Cambridge_Dictionary--38-865c955f/judge.json) |
| Cambridge Dictionary--39 | [Request](run/tasks/Cambridge_Dictionary--39-53c43d56/judge_request.json) · [Error](run/tasks/Cambridge_Dictionary--39-53c43d56/judge.json) | [Request](supplemental/tasks/Cambridge_Dictionary--39-53c43d56/judge_request.json) · [Raw response](supplemental/tasks/Cambridge_Dictionary--39-53c43d56/judge_raw_response.json) | [success](supplemental/tasks/Cambridge_Dictionary--39-53c43d56/judge.json) |
