# Use the official Kali Linux rolling image (Pure Core)
FROM kalilinux/kali-rolling
ENV DEBIAN_FRONTEND=noninteractive

# Step 1: Install core connectivity tools
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl wget git vim zsh net-tools iputils-ping \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Step 2: Install ttyd (Verified Binary Method to avoid repo issues)
RUN curl -L https://github.com/tsl0922/ttyd/releases/download/1.7.3/ttyd.x86_64 -o /usr/local/bin/ttyd && \
    chmod +x /usr/local/bin/ttyd

# Step 3: Setup Oh My Zsh
RUN sh -c "$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)" "" --unattended
RUN chsh -s /usr/bin/zsh

# Step 4: Workspace Prep
RUN mkdir -p /root/workspace
WORKDIR /root/workspace

# Step 5: The Specialist Greeting (Hardened Syntax)
RUN echo 'echo -e "\033[1;36m       _   _  ____  ____  ____  _  _  ___     ____  ____    _  _  __   ____  ____    \033[0m"' >> /root/.zshrc && \
    echo 'echo -e "\033[1;36m      ( )_( )(  _ \(  _ \(  _ \( \/ )(  _ \   (  _ \(  _ \  ( \/ )(  ) (_  _)(  _ \   \033[0m"' >> /root/.zshrc && \
    echo 'echo -e "\033[1;36m       ) _ (  ) _ ( )   / ) _ ( \  /  ) __/    )   / ) _ (  \  /  )(__  )(   )   /   \033[0m"' >> /root/.zshrc && \
    echo 'echo -e "\033[1;36m      (_) (_)(_)(_)(_)\_)(_)(_) (__) (__)     (_)\_)(_)(_)  (__) (____)(__) (_)\_)   \033[0m"' >> /root/.zshrc && \
    echo 'echo -e "\033[1;32m      Welcome to HACKING-OS-ULTRA | PURE KALI EDITION\033[0m"' >> /root/.zshrc && \
    echo 'echo -e "\033[1;33m      AI Specialist (ClawdBot) Active with 8 Master Skills\033[0m"' >> /root/.zshrc && \
    echo 'echo -e "\033[1;35m      RUN: apt update && apt install -y kali-linux-headless\033[0m"' >> /root/.zshrc

EXPOSE 7681

# Start ttyd in Writable Mode
ENTRYPOINT ["ttyd", "-p", "7681", "-W", "zsh"]
