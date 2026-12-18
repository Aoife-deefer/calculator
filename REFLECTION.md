REFLECTION

initail stage- 
I found starting the project difficult, (Struggling to understand each step)
to solve this I emailed a proffesor for clarification. then broke each stage into clear steps with the help of his clarification document.
Then retrived my previose commits and began. intentionally resusing some functions from the labs but adapting them for the course. This allowed me to adapt the labs, which helped me keep track of my work and ensure I was on the right track. smaller errors ie syntax or simple logic errors I solved alone, when it came to more complex issues i used the aid of chatgpt and w3schools to help debug code.

TESTING AND DEBUGGING

When first coding batch_calculator I logged of after finishing and the following day found my code was no longer there. thus tried my best to recommit it from memory but forgot to code the unkown operation check. Thus cause failures in my implementation. I also had imbeded the intentional uncreated 3 decimal place check (thinking my code would work with out it) touse to fix an error in my code. 
as I had already created the functions before fixing the issues came relitavly easy.
In the future I would test the batch calculator more before moving on to the wrong step.

LOCAL AUTOMATION AND CI

creating check.sh allowed for consistant ci testing after push. initially when creating this file i used chmod + x to provide exicutible writes to the check.sh file. 
resulting in a failure when trying to push the results. then creating a hook whihc shows errors at commit instead of having to wait for the push or pull to check. all though this is usful if other workers dont download the hook then the test could falsely pass, thus still making a requirment for ci. recently i tried to push to main which prevented me due to the branch protection, aka enforcing push and pull request and required checks.

DOCKER AND SMOKE TESTING

A challinging aspect of the course work was understanding how smoke testing work, due to it being a new concept. To do this I asked some peers outside of uni on there understanding of smoke testing. as i built caluclator:1.2.0 my understanding change.
this occured due to my failure in attempting to use an image that hadnt been built. which taught me the importance of ordering steps correctly.
further more i had an issues where dispite my expected smoke test being identical it still when running git diff showed a diffrence. this was because the final row (which was empty).
due to whitespace being rejistered as a charciter. to fix this i added thos to the smoke test to remove the final chraciters u --strip-trailing-cr.


