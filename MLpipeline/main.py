from util import config_file
import click

@click.command()
@click.option('--conf_file', required = True, help='path to the conf file')
def main(conf_file):
    conf = config_file.load_yaml(conf_file)

    train_data = conf.get('data', {}).get('train')
    if train_data is None:
        print("Error: 'data' or 'train' key is missing in your config file.")
    else:
        print(train_data)


if __name__ == "__main__":
    main()