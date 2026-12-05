1. ive gone through the problem statement already but i want you to go through once again just in case ive missed out something, explain me both the problems , break down whats expected, requirements, constraints, evaluation metrics, etc. dont code, help me understand the reqs first
2. okay lets begin with problem a, imma share you the datasets etc for problem a, tell me your observations and lemme know how to proceed
3. I've placed the Problem A datasets in the project folder. Use Python and pandas to inspect the CSVs directly from the filesystem. Start with register\_a.csv. Analyse its structure, missing values, duplicates and data patterns. Don't print the entire dataset or start implementing the matching algorithm. Just report your observations.
4. go ahead with the other files too
5. ok what approach do you think we should take? how would you find potential matches and score them using the different fields? also how should we use the sample key to test the results properly , dont code js plan
6. ill share my GitHub repo so that we work on this incrementally. 1st check the existing files and folder sructure. dont make any changes, and suggest if u find smtg or how u want to organise the project based on the provided reqts
7. okay, let's set up the repo first. keep both problems in separate folders, add a readme and gitignore, and make sure the datasets and .venv aren't pushed. don't start coding yet. show me the folder structure once done.
8. this is my pvt repo https://github.com/Yashwant1105/solvendo-task.git
9. let's build this incrementally. work on one small component at a time, test it properly, and only move ahead once it works. keep the code modular and commit each stable milestone separately. don't push anything without asking me.
10. yeah, go ahead with the holdout first, use a fixed random seed and make sure those 500 rows aren't used for tuning later, commit it once tested, then move on to cleaning the remaining fields
11. yes proceed with standard library only, add routes one at a times
12. do scoring using the standard library, build it step by step and test each part, use grouped cross validation on the development data and compare precision, recall and f1 at different thresholds, leave the holdout untouched and don't push yet
13. assemble the full program, train on the 2000 development rows, save the model weights and create run.sh, then test the full pipeline and run the format checker, keep the holdout untouched for now and don't push anything yet
14. yes, test it on linux with docker
15. yeah, first add setup.md with the python requirements, run instructions and linux test results, then do the holdout evaluation exactly once and record the results in claims.json, don't use the holdout for tuning or changing the model
16. what technique did you use for similarity matching? character level tf-idf+ cosine similarity? or fuzzy string matching
17. are we done with problem a?
18. have you performed the regression testing?
19. yeah add both tests, use only the development data and don't touch the holdout, make sure the score check has a small tolerance and the output matches the committed csv exactly, test that both actually catch failures, then run all tests and commit separately, don't change the model or push anything
20. give me the current metrics vs the expected metrics comparison
21. keep the current claims and move on to problem b
22. what were the requirements for problem b? whats the task about
23. start verifying the claims against primary sources
24. add the prompt history
25. 



