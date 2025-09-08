Your task is to create a new worktree named $ARGUMENTS in the .trees/$ARGUMENTS folder. 

Follow these steps:
1. Check if an existing folder in the .trees folder with the name $ARGUMENTS already exists. 
   If it does, stop here and tell the user the worktree already exisits.

2. Create a new git worktree in the .trees folder with the name $ARGUMENTS.

3. Syslink the .venv folder into the worktreee directory

4. Launches a new VScode editor instance in that directory by running the 
'code' command. 