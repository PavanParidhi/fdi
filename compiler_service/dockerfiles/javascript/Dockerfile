FROM node:18

# Install common global npm packages
RUN npm install -g \
    jest \
    nodemon
WORKDIR /usr/src/app

# Install popular local libraries that can be required by user code
RUN npm install \
    axios \
    lodash \
    moment \
    express
# This command keeps the container running
CMD ["tail", "-f", "/dev/null"]
