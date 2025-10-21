# Use an official Node.js runtime as a parent image
FROM node:18-slim

# Set the working directory in the container
WORKDIR /usr/src/app

# FIX: Install TypeScript, ts-node, and other dependencies locally
# so the Node.js --loader can find them in node_modules.
RUN npm install \
    typescript \
    ts-node \
    jest \
    axios \
    lodash \
    moment \
    @types/jest \
    @types/lodash \
    @types/node

# This command keeps the container running so the main server can execute
# commands in it.
CMD ["tail", "-f", "/dev/null"]

