import os

bash_script = r'''#!/bin/bash
cat << 'EOF' > generator.cpp
#include <iostream>
#include <fstream>
int main() {
    std::ofstream outFile("rsp.sh");
    outFile << "#!/bin/bash\n"
            << "echo '--- ROCK PAPER SCISSORS (DOCKER EDITION) ---'\n"
            << "echo -n 'Choice: '\n"
            << "read user_ch\n"
            << "cheat_chance=$(( 42 + RANDOM % 26 ))\n"
            << "roll=$(( 1 + RANDOM%100 ))\n"
            << "if [ $roll -le $cheat_chance ]; then\n"
            << "    if [ \"$user_ch\" == \"rock\" ]; then bot_ch=\"paper\"\n"
            << "    elif [ \"$user_ch\" == \"scissors\" ]; then bot_ch=\"rock\"\n"
            << "    else bot_ch=\"scissors\"\n"
            << "    fi\n"
            << "else\n"
            << "    options=(\"rock\" \"paper\" \"scissors\")\n"
            << "    bot_ch=${options[$(( RANDOM % 3 ))]}\n"
            << "fi\n"
            << "echo \"Bot choice: $bot_ch\"\n"
            << "if [ \"$user_ch\" == \"$bot_ch\" ]; then echo \"It's a draw\"\n"
            << "elif [[ (\"$user_ch\" == \"rock\" && \"$bot_ch\" == \"scissors\") || (\"$user_ch\" == \"scissors\" && \"$bot_ch\" == \"paper\") || (\"$user_ch\" == \"paper\" && \"$bot_ch\" == \"rock\") ]]; then echo \"You won!\"\n"
            << "else echo \"Bot won!\"\n"
            << "fi\n";
    outFile.close();
    return 0;
}
EOF
g++ generator.cpp -o generator && ./generator
'''

with open("step2.sh", "w") as f:
    f.write(bash_script)