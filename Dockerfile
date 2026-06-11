# Use a Node.js base image with Debian Bullseye
FROM node:18-bullseye

# Install Python, pip, and system dependencies for OpenCV
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    libgl1-mesa-glx \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Set up alias/symlink so that 'py' command calls python3 (as server/routes/predict.js spawns 'py')
RUN ln -s /usr/bin/python3 /usr/bin/py || true

# Set the working directory
WORKDIR /app

# Copy package.json and package-lock.json from server
COPY server/package*.json ./server/

# Install Node.js dependencies for backend
WORKDIR /app/server
RUN npm install

# Go back to /app
WORKDIR /app

# Copy ml_models folder and install Python requirements
COPY ml_models/ ./ml_models/
RUN pip3 install --no-cache-dir tensorflow numpy opencv-python-headless

# Copy the rest of the application files (like server folder, config.json, etc.)
COPY server/ ./server/

# Expose the backend port
ENV PORT=5000
EXPOSE 5000

# Start the Node.js server
WORKDIR /app/server
CMD ["node", "index.js"]
